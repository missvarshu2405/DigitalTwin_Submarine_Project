"""
FILE 4: RANDOM FOREST TRAINER
Classification model for emergency situation detection
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.switch_backend('Agg')
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import pickle
import os

class EmergencyClassifier:
    """Random Forest classifier for emergency detection"""
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = [
            'depth', 'speed', 'hull_stress', 'engine_temp',
            'fuel', 'oxygen', 'battery'
        ]
        self.target_name = 'emergency_status'
    
    def train(self, df: pd.DataFrame):
        """Train Random Forest classifier"""
        print("="*70)
        print("🌲 TRAINING RANDOM FOREST CLASSIFIER")
        print("="*70)
        
        # Extract features and target
        X = df[self.feature_names]
        y = df[self.target_name]
        
        print(f"  Features: {len(self.feature_names)}")
        print(f"  Samples: {len(X):,}")
        print(f"  Emergency cases: {y.sum()} ({y.mean()*100:.1f}%)")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        print("\n🌲 Training Random Forest...")
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            class_weight='balanced',
            n_jobs=-1
        )
        
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate
        train_acc = accuracy_score(y_train, self.model.predict(X_train_scaled))
        test_acc = accuracy_score(y_test, self.model.predict(X_test_scaled))
        
        print(f"\n✅ TRAINING COMPLETE")
        print(f"  Train Accuracy: {train_acc*100:.1f}%")
        print(f"  Test Accuracy: {test_acc*100:.1f}%")
        
        # Feature importance
        importance = pd.DataFrame({
            'Feature': self.feature_names,
            'Importance': self.model.feature_importances_
        }).sort_values('Importance', ascending=False)
        
        print(f"\n📊 Feature Importance:")
        print(importance.to_string(index=False))
        
        # Confusion matrix
        y_pred = self.model.predict(X_test_scaled)
        cm = confusion_matrix(y_test, y_pred)
        
        print(f"\n📊 Confusion Matrix:")
        print(f"              Predicted")
        print(f"           Safe  Emergency")
        print(f"Safe       {cm[0,0]:<6} {cm[0,1]:<6}")
        print(f"Emergency  {cm[1,0]:<6} {cm[1,1]:<6}")
        
        # Detailed report
        print(f"\n📊 Classification Report:")
        print(classification_report(y_test, y_pred, 
                                   target_names=['Safe', 'Emergency']))
        
        return self.model, X_test_scaled, y_test
    
    def predict(self, X):
        """Make predictions"""
        X_scaled = self.scaler.transform(X)
        return self.model.predict(X_scaled)
    
    def predict_proba(self, X):
        """Predict probabilities"""
        X_scaled = self.scaler.transform(X)
        return self.model.predict_proba(X_scaled)
    
    def plot_feature_importance(self, save_path='outputs/rf_feature_importance.png'):
        """Plot feature importance"""
        if self.model is None:
            return
        
        importance = pd.DataFrame({
            'Feature': self.feature_names,
            'Importance': self.model.feature_importances_
        }).sort_values('Importance', ascending=True)
        
        plt.figure(figsize=(10, 6))
        plt.barh(importance['Feature'], importance['Importance'], color='steelblue')
        plt.xlabel('Importance', fontsize=12)
        plt.title('Random Forest - Feature Importance', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3, axis='x')
        plt.tight_layout()
        
        os.makedirs('outputs', exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"\n📊 Feature importance plot saved: {save_path}")
        plt.close()
    
    def save_model(self, model_path='models/rf_classifier.pkl', 
                   scaler_path='models/rf_scaler.pkl'):
        """Save model and scaler"""
        os.makedirs('models', exist_ok=True)
        
        with open(model_path, 'wb') as f:
            pickle.dump(self.model, f)
        print(f"💾 Model saved: {model_path}")
        
        with open(scaler_path, 'wb') as f:
            pickle.dump(self.scaler, f)
        print(f"💾 Scaler saved: {scaler_path}")
    
    def load_model(self, model_path='models/rf_classifier.pkl',
                   scaler_path='models/rf_scaler.pkl'):
        """Load model and scaler"""
        with open(model_path, 'rb') as f:
            self.model = pickle.load(f)
        print(f"✅ Model loaded: {model_path}")
        
        with open(scaler_path, 'rb') as f:
            self.scaler = pickle.load(f)
        print(f"✅ Scaler loaded: {scaler_path}")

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
    
    # Create and train classifier
    classifier = EmergencyClassifier()
    classifier.train(df)
    
    # Save
    classifier.plot_feature_importance()
    classifier.save_model()
    
    print("\n✅ RANDOM FOREST TRAINING COMPLETE!")
    return classifier

if __name__ == "__main__":
    rf_model = main()
