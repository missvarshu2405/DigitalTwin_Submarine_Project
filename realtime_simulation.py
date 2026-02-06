"""
FILE 6: REAL-TIME SIMULATION
Complete mission simulation with AI predictions and monitoring
"""

import numpy as np
import pandas as pd
import sys
import os
import pickle
from collections import deque
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from submarine_physics import SubmarinePhysics
except ImportError:
    from src.submarine_physics import SubmarinePhysics

def run_simulation(duration=200, mission_type='patrol'):
    """
    Run complete submarine mission simulation
    
    Args:
        duration: Simulation time in seconds
        mission_type: Type of mission ('patrol', 'transit', 'stealth', 'training')
    
    Returns:
        DataFrame with simulation history
    """
    
    print("="*70)
    print("🚀 STARTING SUBMARINE MISSION SIMULATION")
    print("="*70)
    print(f"  Mission Type: {mission_type}")
    print(f"  Duration: {duration}s ({duration/60:.1f} minutes)")
    
    # Initialize submarine
    submarine = SubmarinePhysics()
    history = []
    alerts_log = []
    
    # Mission profiles
    mission_profiles = {
        'patrol': {
            'depths': [0, 100, 150, 200, 250, 200, 100, 50, 0],
            'speeds': [0, 10, 12, 15, 12, 10, 8, 5, 0]
        },
        'transit': {
            'depths': [0, 80, 100, 100, 80, 0],
            'speeds': [0, 15, 20, 20, 15, 5]
        },
        'stealth': {
            'depths': [0, 200, 250, 300, 250, 200, 0],
            'speeds': [0, 5, 6, 5, 5, 4, 0]
        },
        'training': {
            'depths': [0, 50, 100, 150, 100, 50, 0],
            'speeds': [0, 8, 12, 10, 8, 5, 0]
        }
    }
    
    profile = mission_profiles.get(mission_type, mission_profiles['patrol'])
    mission_depth = profile['depths']
    mission_speed = profile['speeds']
    
    print(f"\n🎯 Mission Profile:")
    print(f"  Max Depth: {max(mission_depth)}m")
    print(f"  Max Speed: {max(mission_speed)} knots")
    print(f"\n⏱️  Starting simulation...")
    
    # Run simulation
    for t in range(duration):
        # Determine mission phase
        phase = min(int(t / (duration / len(mission_depth))), len(mission_depth)-1)
        target_depth = mission_depth[phase]
        target_speed = mission_speed[phase]
        
        # Add random disturbances (10% chance)
        if np.random.random() < 0.1:
            target_depth += np.random.uniform(-20, 20)
            target_speed += np.random.uniform(-2, 2)
        
        # Update submarine
        state = submarine.update(target_depth, target_speed, dt=1.0)
        history.append(state)
        
        # Check for alerts
        alerts = submarine.check_critical_alerts()
        if alerts:
            for alert in alerts:
                alerts_log.append(f"t={t}s: {alert}")
        
        # Progress update
        if t % 50 == 0 and t > 0:
            print(f"    t={t}s | Depth={state['depth']:.1f}m | "
                  f"Speed={state['speed']:.1f}kts | Safety={submarine.get_safety_score():.0f}%")
    
    # Convert to DataFrame
    df_history = pd.DataFrame(history)
    
    print(f"\n✅ SIMULATION COMPLETE")
    print(f"  Total timesteps: {len(history)}")
    print(f"  Total alerts: {len(alerts_log)}")
    print(f"  Final depth: {df_history['depth'].iloc[-1]:.1f}m")
    print(f"  Final safety: {submarine.get_safety_score():.1f}%")
    
    if alerts_log:
        print(f"\n🔔 Sample Alerts:")
        for alert in alerts_log[:5]:
            print(f"  {alert}")
    
    return df_history, alerts_log

def run_ai_simulation(duration=200):
    """
    Run simulation with AI predictions
    """
    print("="*70)
    print("🤖 INTELLIGENT MISSION SIMULATION WITH AI")
    print("="*70)
    
    # Check if models exist
    lstm_path = 'models/lstm_model.h5'
    rf_path = 'models/rf_classifier.pkl'
    
    has_lstm = os.path.exists(lstm_path)
    has_rf = os.path.exists(rf_path)
    
    if not has_lstm or not has_rf:
        print("\n⚠️  AI models not found. Running simulation without AI predictions.")
        print("   Train models first using 03_lstm_trainer.py and 04_random_forest_trainer.py")
        return run_simulation(duration)
    
    # Load models
    print("\n📦 Loading AI models...")
    
    try:
        from tensorflow import keras
        lstm_model = keras.models.load_model(lstm_path)
    except:
        # Try loading fallback sklearn model
        try:
            with open(lstm_path.replace('.h5', '.pkl'), 'rb') as f:
                lstm_model = pickle.load(f)
            print(" Using fallback LSTM model")
        except:
             print("⚠️  No LSTM model found")
             return run_simulation(duration)

    try:
        with open(rf_path, 'rb') as f:
            rf_classifier = pickle.load(f)
        with open('models/rf_scaler.pkl', 'rb') as f:
            rf_scaler = pickle.load(f)
        
        print("✅ AI models loaded successfully")
    except Exception as e:
        print(f"⚠️  Error loading models: {e}")
        return run_simulation(duration)
    
    # Load LSTM scalers
    try:
        with open('models/lstm_scalers.pkl', 'rb') as f:
            scalers = pickle.load(f)
            lstm_scaler_X = scalers['scaler_X']
            lstm_scaler_y = scalers['scaler_y']
    except Exception as e:
        print(f"⚠️  Error loading LSTM scalers: {e}")
        return run_simulation(duration)

    # Run simulation with AI
    from collections import deque
    
    submarine = SubmarinePhysics()
    history = []
    predictions = []
    alerts_log = []
    
    # Sequence buffer for LSTM (needs 20 steps)
    feature_names = [
        'depth', 'speed', 'pitch', 'engine_temp', 'reactor_temp',
        'fuel', 'oxygen', 'battery', 'ballast', 'reactor_power_output'
    ]
    sequence_buffer = deque(maxlen=20)
    
    mission_depth = [0, 100, 150, 200, 250, 200, 100, 50, 0]
    mission_speed = [0, 10, 12, 15, 12, 10, 8, 5, 0]
    
    print("\n⏱️  Starting AI-powered simulation...")
    
    for t in range(duration):
        phase = min(int(t / (duration / len(mission_depth))), len(mission_depth)-1)
        target_depth = mission_depth[phase]
        target_speed = mission_speed[phase]
        
        if np.random.random() < 0.1:
            target_depth += np.random.uniform(-20, 20)
        
        state = submarine.update(target_depth, target_speed, dt=1.0)
        history.append(state)
        
        # AI Classification
        if t > 0:
            try:
                # Random Forest Classification
                rf_features = np.array([[
                    state['depth'], state['speed'], state['hull_stress'],
                    state['engine_temp'], state['fuel'], state['oxygen'], state['battery']
                ]])
                rf_features_scaled = rf_scaler.transform(rf_features)
                emergency_prob = rf_classifier.predict_proba(rf_features_scaled)[0][1]
                
                if emergency_prob > 0.7:
                    alerts_log.append(f"🤖 t={t}s: AI detected high emergency risk ({emergency_prob*100:.0f}%)")
                
                # LSTM Prediction
                current_features = [state[f] for f in feature_names]
                sequence_buffer.append(current_features)
                
                if len(sequence_buffer) == 20:
                    # Predict future stress
                    seq_array = np.array(sequence_buffer).reshape(1, 20, len(feature_names))
                    
                    # Flatten for scaler (scaler expects 2D array)
                    n_samples, n_timesteps, n_features = seq_array.shape
                    seq_reshaped = seq_array.reshape(-1, n_features)
                    seq_scaled = lstm_scaler_X.transform(seq_reshaped)
                    seq_scaled = seq_scaled.reshape(n_samples, n_timesteps, n_features)
                    
                    pred_scaled = lstm_model.predict(seq_scaled, verbose=0)
                    pred_stress = lstm_scaler_y.inverse_transform(pred_scaled)[0][0]
                    
                    predictions.append({
                        'time': t,
                        'predicted_stress': pred_stress,
                        'actual_stress': state['hull_stress']  # For comparison later
                    })
                    
                    if pred_stress > 350:
                         alerts_log.append(f"🔮 t={t}s: LSTM predicts CRITICAL STRESS in 10s ({pred_stress:.1f} MPa)")

            except Exception as e:
                # print(f"AI Error: {e}")
                pass
        
        # System alerts
        for alert in submarine.check_critical_alerts():
            alerts_log.append(f"t={t}s: {alert}")
        
        if t % 50 == 0 and t > 0:
            print(f"    t={t}s | Depth={state['depth']:.1f}m | Safety={submarine.get_safety_score():.0f}%")
    
    df_history = pd.DataFrame(history)
    
    print(f"\n✅ AI SIMULATION COMPLETE")
    print(f"  Timesteps: {len(history)}")
    print(f"  AI Alerts: {len([a for a in alerts_log if '🤖' in a])}")
    print(f"  System Alerts: {len(alerts_log)}")
    
    return df_history, alerts_log

def save_simulation_results(df_history, alerts_log, filepath='outputs/simulation_results.csv'):
    """Save simulation results to CSV"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    df_history.to_csv(filepath, index=False)
    print(f"\n💾 Simulation results saved: {filepath}")
    
    # Save alerts
    alerts_file = filepath.replace('.csv', '_alerts.txt')
    with open(alerts_file, 'w') as f:
        f.write('\n'.join(alerts_log))
    print(f"💾 Alerts log saved: {alerts_file}")

def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Run submarine simulation')
    parser.add_argument('--duration', type=int, default=200, help='Simulation duration (seconds)')
    parser.add_argument('--mission', type=str, default='patrol', 
                       choices=['patrol', 'transit', 'stealth', 'training'],
                       help='Mission type')
    parser.add_argument('--ai', action='store_true', help='Use AI predictions')
    
    args = parser.parse_args()
    
    if args.ai:
        df_history, alerts = run_ai_simulation(args.duration)
    else:
        df_history, alerts = run_simulation(args.duration, args.mission)
    
    save_simulation_results(df_history, alerts)
    
    print("\n" + "="*70)
    print("✅ SIMULATION COMPLETE - Results saved to outputs/")
    print("="*70)

if __name__ == "__main__":
    import sys
    # If no arguments provided, run INTERACTIVE mode
    if len(sys.argv) == 1:
        print("="*70)
        print("🚀 INTERACTIVE MISSION CONFIGURATION")
        print("="*70)
        
        # 1. Duration
        try:
            d_in = input("\nEnter simulation duration in seconds [default: 200]: ").strip()
            duration = int(d_in) if d_in else 200
        except ValueError:
            print("Invalid input. Using default 200s")
            duration = 200
            
        # 2. Mission Type
        print("\nAvailable Mission Types:")
        print(" [1] Patrol (default)")
        print(" [2] Fast Transit")
        print(" [3] Stealth Operation")
        print(" [4] Training Exercise")
        
        m_map = {'1': 'patrol', '2': 'transit', '3': 'stealth', '4': 'training'}
        m_in = input("Select mission type [1-4]: ").strip()
        mission_type = m_map.get(m_in, 'patrol')
        
        # 3. AI Mode
        ai_in = input("\nEnable AI predictions? (y/n) [default: n]: ").strip().lower()
        use_ai = ai_in == 'y'
        
        print(f"\n✅ Configured: {mission_type.upper()} | {duration}s | AI={'ON' if use_ai else 'OFF'}\n")
        
        if use_ai:
            df_history, alerts = run_ai_simulation(duration)
        else:
            df_history, alerts = run_simulation(duration, mission_type)
            
        save_simulation_results(df_history, alerts)
        
    else:
        main()
