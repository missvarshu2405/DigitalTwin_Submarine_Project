"""
FILE 3: LSTM TRAINER
Time series prediction for hull stress using LSTM neural network
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.switch_backend('Agg')
import json
import os
import pickle
from sklearn.preprocessing import StandardScaler

try:
    import tensorflow as tf
    from tensorflow import keras
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False
    print("⚠️ TensorFlow not available. Using Scikit-Learn fallback.")

class LSTMPredictor:
    """LSTM Neural Network for predicting future hull stress"""
    
    def __init__(self, look_back=20, prediction_horizon=10):
        self.look_back = look_back
        self.prediction_horizon = prediction_horizon
        self.model = None
        self.scaler_X = StandardScaler()
        self.scaler_y = StandardScaler()
        self.history = None
        self.feature_names = [
            'depth', 'speed', 'pitch', 'engine_temp', 'reactor_temp',
            'fuel', 'oxygen', 'battery', 'ballast', 'reactor_power_output'
        ]
        self.target_name = 'hull_stress'
        self.model_type = 'tensorflow' if TF_AVAILABLE else 'sklearn'
    
    def prepare_sequences(self, df: pd.DataFrame):
        """Convert dataframe to sequences for LSTM"""
        print("="*70)
        print("📊 PREPARING LSTM SEQUENCES")
        print("="*70)
        print(f"  Look-back: {self.look_back}s | Horizon: {self.prediction_horizon}s")
        
        features_data = df[self.feature_names].values
        target_data = df[self.target_name].values
        
        # Vectorized sequence generation using stride_tricks
        # This is significantly faster than the previous loop-based approach
        n_samples = len(df) - self.look_back - self.prediction_horizon
        
        # Create X sequences
        # Shape: (n_samples, look_back, n_features)
        stride_curr, stride_elem = features_data.strides
        X = np.lib.stride_tricks.as_strided(
            features_data, 
            shape=(n_samples, self.look_back, len(self.feature_names)),
            strides=(stride_curr, stride_curr, stride_elem)
        )
        
        # Create y targets
        # Shape: (n_samples, 1)
        # We want the value at look_back + prediction_horizon for each window starting at i
        # The target index for window starting at i is i + look_back + prediction_horizon - 1
        # Wait, original code was: i + look_back + prediction_horizon
        # Let's align exactly with original logic:
        # Original: i goes 0 to len - lb - ph
        # y[i] = target[i + lb + ph]
        y_indices = np.arange(n_samples) + self.look_back + self.prediction_horizon
        y = target_data[y_indices].reshape(-1, 1)
        
        print(f"  X shape: {X.shape} | y shape: {y.shape}")
        return X, y
    
    def build_model(self):
        """Build LSTM or Fallback architecture"""
        print("\n🏗️ BUILDING MODEL")
        
        if self.model_type == 'tensorflow':
            model = keras.Sequential([
                keras.layers.LSTM(128, activation='relu', return_sequences=True,
                                input_shape=(self.look_back, len(self.feature_names))),
                keras.layers.Dropout(0.3),
                keras.layers.LSTM(64, activation='relu', return_sequences=True),
                keras.layers.Dropout(0.3),
                keras.layers.LSTM(32, activation='relu'),
                keras.layers.Dropout(0.2),
                keras.layers.Dense(16, activation='relu'),
                keras.layers.Dense(1)
            ])
            
            model.compile(
                optimizer=keras.optimizers.Adam(learning_rate=0.001),
                loss='huber',
                metrics=['mae', 'mse']
            )
            print("✅ LSTM Model built (TensorFlow)")
        else:
            from sklearn.ensemble import RandomForestRegressor
            model = RandomForestRegressor(n_estimators=100, n_jobs=-1, random_state=42)
            print("✅ Random Forest Regressor built (Fallback for TensorFlow)")
            
        self.model = model
        return model
    
    def train(self, X_train, y_train, X_val, y_val, epochs=50, batch_size=64):
        """Train the model"""
        print(f"\n🎓 TRAINING MODEL ({self.model_type})")
        
        # Reshape for scaling
        n_samples, n_timesteps, n_features = X_train.shape
        X_train_reshaped = X_train.reshape(-1, n_features)
        X_val_reshaped = X_val.reshape(-1, n_features)
        
        X_train_scaled = self.scaler_X.fit_transform(X_train_reshaped)
        X_val_scaled = self.scaler_X.transform(X_val_reshaped)
        
        # Reshape back for training
        if self.model_type == 'tensorflow':
            X_train_final = X_train_scaled.reshape(n_samples, n_timesteps, n_features)
            X_val_final = X_val_scaled.reshape(len(X_val), n_timesteps, n_features)
        else:
            # Flatten time series for sklearn: (n_samples, n_timesteps * n_features)
            X_train_final = X_train_scaled.reshape(n_samples, -1)
            X_val_final = X_val_scaled.reshape(len(X_val), -1)
            
        y_train_scaled = self.scaler_y.fit_transform(y_train)
        y_val_scaled = self.scaler_y.transform(y_val)
        
        os.makedirs('models', exist_ok=True)
        
        if self.model_type == 'tensorflow':
            callbacks = [
                keras.callbacks.EarlyStopping(monitor='val_loss', patience=10, 
                                             restore_best_weights=True, verbose=1),
                keras.callbacks.ReduceLROnPlateau(monitor='val_loss', factor=0.5, 
                                                 patience=5, verbose=1),
                keras.callbacks.ModelCheckpoint('models/lstm_best.h5', 
                                               monitor='val_loss', save_best_only=True)
            ]
            
            self.history = self.model.fit(
                X_train_final, y_train_scaled,
                validation_data=(X_val_final, y_val_scaled),
                epochs=epochs,
                batch_size=batch_size,
                callbacks=callbacks,
                verbose=1
            )
            
            val_loss, val_mae, val_mse = self.model.evaluate(X_val_final, y_val_scaled, verbose=0)
            actual_mae = val_mae * self.scaler_y.scale_[0]
            
        else:
            # Sklearn training
            self.model.fit(X_train_final, y_train_scaled.ravel())
            
            # Evaluate
            y_pred_scaled = self.model.predict(X_val_final)
            val_mae_scaled = np.mean(np.abs(y_pred_scaled - y_val_scaled.ravel()))
            actual_mae = val_mae_scaled * self.scaler_y.scale_[0]
            
            # Mock history for plotting
            class MockHistory:
                def __init__(self):
                    self.history = {
                        'loss': [0]*epochs, 'val_loss': [0]*epochs,
                        'mae': [0]*epochs, 'val_mae': [0]*epochs
                    }
            self.history = MockHistory()

        print(f"\n✅ TRAINING COMPLETE")
        print(f"  Val MAE: {actual_mae:.2f} MPa")
        
        return self.history
    
    def predict(self, X):
        """Make predictions"""
        n_samples, n_timesteps, n_features = X.shape
        X_reshaped = X.reshape(-1, n_features)
        X_scaled = self.scaler_X.transform(X_reshaped)
        
        if self.model_type == 'tensorflow':
            X_final = X_scaled.reshape(n_samples, n_timesteps, n_features)
            y_pred_scaled = self.model.predict(X_final, verbose=0)
        else:
            X_final = X_scaled.reshape(n_samples, -1)
            y_pred_scaled = self.model.predict(X_final).reshape(-1, 1)
            
        y_pred = self.scaler_y.inverse_transform(y_pred_scaled)
        
        return y_pred.flatten()
    
    def plot_training_history(self, save_path='outputs/lstm_training_history.png'):
        """Plot training history"""
        if self.history is None:
            return
        
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))
        
        axes[0].plot(self.history.history['loss'], label='Train Loss', linewidth=2)
        axes[0].plot(self.history.history['val_loss'], label='Val Loss', linewidth=2)
        axes[0].set_title('Model Loss', fontsize=14, fontweight='bold')
        axes[0].set_xlabel('Epoch')
        axes[0].set_ylabel('Loss')
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)
        
        axes[1].plot(self.history.history['mae'], label='Train MAE', linewidth=2)
        axes[1].plot(self.history.history['val_mae'], label='Val MAE', linewidth=2)
        axes[1].set_title('Mean Absolute Error', fontsize=14, fontweight='bold')
        axes[1].set_xlabel('Epoch')
        axes[1].set_ylabel('MAE')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        os.makedirs('outputs', exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"\n📊 Plot saved: {save_path}")
        plt.close()
    
    def save_model(self, model_path='models/lstm_model.h5', 
                   scaler_path='models/lstm_scalers.pkl',
                   config_path='models/lstm_config.json'):
        """Save model and scalers"""
        os.makedirs('models', exist_ok=True)
        
        if self.model_type == 'tensorflow':
            self.model.save(model_path)
            print(f"💾 Model saved: {model_path}")
        else:
            pkl_path = model_path.replace('.h5', '.pkl')
            with open(pkl_path, 'wb') as f:
                pickle.dump(self.model, f)
            print(f"💾 Model saved (sklearn): {pkl_path}")
        
        with open(scaler_path, 'wb') as f:
            pickle.dump({'scaler_X': self.scaler_X, 'scaler_y': self.scaler_y}, f)
        print(f"💾 Scalers saved: {scaler_path}")
        
        config = {
            'look_back': self.look_back,
            'prediction_horizon': self.prediction_horizon,
            'feature_names': self.feature_names,
            'target_name': self.target_name,
            'model_type': self.model_type
        }
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"💾 Config saved: {config_path}")

def main():
    """Main training function"""
    print("="*70)
    print("📂 LOADING TRAINING DATA")
    print("="*70)
    
    data_path = 'data/submarine_training_data.csv'
    if not os.path.exists(data_path):
        print(f"❌ Data file not found: {data_path}")
        print("Run 02_data_generator.py first!")
        return
    
    df = pd.read_csv(data_path)
    print(f"✅ Data loaded: {len(df):,} samples")
    
    # Create LSTM
    lstm = LSTMPredictor(look_back=20, prediction_horizon=10)
    
    # Prepare sequences
    X, y = lstm.prepare_sequences(df)
    
    # Split
    split_idx = int(0.8 * len(X))
    X_train, X_val = X[:split_idx], X[split_idx:]
    y_train, y_val = y[:split_idx], y[split_idx:]
    
    # Build and train
    lstm.build_model()
    lstm.train(X_train, y_train, X_val, y_val, epochs=30, batch_size=64)
    
    # Save
    lstm.plot_training_history()
    lstm.save_model()
    
    print("\n✅ LSTM TRAINING COMPLETE!")
    return lstm

if __name__ == "__main__":
    lstm_model = main()
