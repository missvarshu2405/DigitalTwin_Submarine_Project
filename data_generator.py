"""
FILE 2: DATA GENERATOR
Generates realistic submarine operational data with multiple mission types
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from src.submarine_physics import SubmarinePhysics
except ImportError:
    from submarine_physics import SubmarinePhysics


class MissionDataGenerator:
    """Generate realistic submarine operational data"""
    
    def __init__(self):
        self.submarine = SubmarinePhysics()
        
        # Mission type definitions
        self.mission_types = {
            'deep_patrol': {
                'name': 'Deep Patrol',
                'depth_range': (250, 450),
                'speed_range': (5, 12),
                'duration_range': (400, 600)
            },
            'fast_transit': {
                'name': 'Fast Transit',
                'depth_range': (50, 200),
                'speed_range': (15, 22),
                'duration_range': (300, 450)
            },
            'stealth_operation': {
                'name': 'Stealth Operation',
                'depth_range': (150, 300),
                'speed_range': (3, 8),
                'duration_range': (500, 700)
            },
            'training_exercise': {
                'name': 'Training Exercise',
                'depth_range': (0, 250),
                'speed_range': (0, 18),
                'duration_range': (400, 550)
            },
            'emergency_dive': {
                'name': 'Emergency Dive',
                'depth_range': (0, 500),
                'speed_range': (12, 20),
                'duration_range': (200, 350)
            }
        }
    
    def generate_mission_profile(self, mission_type: dict, duration: int):
        """Generate depth and speed profile for a mission"""
        depths = np.zeros(duration)
        speeds = np.zeros(duration)
        pitches = np.zeros(duration)
        
        # Mission phases
        descent_phase = int(duration * 0.15)
        operational_phase = int(duration * 0.70)
        
        for i in range(duration):
            if i < descent_phase:
                # Descent
                progress = i / descent_phase
                depths[i] = mission_type['depth_range'][0] * progress
                speeds[i] = np.random.uniform(*mission_type['speed_range'])
                pitches[i] = -8 * progress
            elif i < descent_phase + operational_phase:
                # Operational
                base_depth = np.mean(mission_type['depth_range'])
                depth_variation = np.sin((i - descent_phase) * 0.02) * 50
                noise = np.random.normal(0, 20)
                depths[i] = np.clip(
                    base_depth + depth_variation + noise,
                    mission_type['depth_range'][0],
                    mission_type['depth_range'][1]
                )
                speeds[i] = np.clip(
                    np.mean(mission_type['speed_range']) + np.random.uniform(-3, 3),
                    mission_type['speed_range'][0],
                    mission_type['speed_range'][1]
                )
                pitches[i] = np.random.uniform(-5, 5)
            else:
                # Ascent
                progress = (i - descent_phase - operational_phase) / (duration - descent_phase - operational_phase)
                depths[i] = depths[descent_phase + operational_phase - 1] * (1 - progress)
                speeds[i] = mission_type['speed_range'][0] + 3
                pitches[i] = 5 * progress
        
        return depths, speeds, pitches
    
    def inject_anomalies(self, depths, speeds, pitches, anomaly_probability=0.05):
        """Inject realistic anomalies"""
        duration = len(depths)
        for i in range(duration):
            if np.random.random() < anomaly_probability:
                anomaly = np.random.choice(['extreme_maneuver', 'depth_excursion', 'speed_surge'])
                
                if anomaly == 'extreme_maneuver':
                    depths[i:i+10] += np.random.uniform(-50, 50)
                    pitches[i:i+10] += np.random.uniform(-10, 10)
                elif anomaly == 'depth_excursion':
                    depths[i:i+20] += np.random.uniform(50, 100)
                elif anomaly == 'speed_surge':
                    speeds[i:i+15] += np.random.uniform(3, 8)
        
        return depths, speeds, pitches
    
    def generate_single_mission(self, mission_id: int, mission_type_key: str):
        """Generate complete data for a single mission"""
        mission_type = self.mission_types[mission_type_key]
        duration = np.random.randint(*mission_type['duration_range'])
        
        print(f"  🎯 Mission {mission_id}: {mission_type['name']} ({duration}s)")
        
        # Generate profiles
        depths, speeds, pitches = self.generate_mission_profile(mission_type, duration)
        depths, speeds, pitches = self.inject_anomalies(depths, speeds, pitches)
        
        # Reset submarine
        self.submarine.reset_state()
        
        # Simulate mission
        mission_data = []
        start_time = datetime.now() + timedelta(days=mission_id)
        
        for t in range(duration):
            state = self.submarine.update(depths[t], speeds[t], pitches[t], dt=1.0)
            
            record = {
                'mission_id': mission_id,
                'mission_type': mission_type['name'],
                'timestamp': start_time + timedelta(seconds=t),
                **state,
                'hull_failure': 1 if state['hull_stress'] > 400 else 0,
                'engine_failure': 1 if state['engine_temp'] > 150 else 0,
                'oxygen_critical': 1 if state['oxygen'] < 30 else 0,
                'fuel_critical': 1 if state['fuel'] < 20 else 0,
                'emergency_status': 1 if (
                    state['hull_stress'] > 400 or state['engine_temp'] > 150 or
                    state['oxygen'] < 30 or state['fuel'] < 10
                ) else 0,
                'safety_score': self.submarine.get_safety_score()
            }
            mission_data.append(record)
        
        return mission_data
    
    def generate_dataset(self, n_missions: int = 25) -> pd.DataFrame:
        """Generate complete dataset with multiple missions"""
        print("=" * 70)
        print("🚢 GENERATING SUBMARINE OPERATIONAL DATASET")
        print("=" * 70)
        
        mission_keys = list(self.mission_types.keys())
        missions_per_type = n_missions // len(mission_keys)
        mission_distribution = {k: missions_per_type for k in mission_keys}
        mission_distribution[mission_keys[0]] += n_missions % len(mission_keys)
        
        all_data = []
        mission_id = 0
        
        for mission_type_key, count in mission_distribution.items():
            print(f"\n📋 Generating {count} x {self.mission_types[mission_type_key]['name']} missions...")
            for i in range(count):
                mission_data = self.generate_single_mission(mission_id, mission_type_key)
                all_data.extend(mission_data)
                mission_id += 1
        
        df = pd.DataFrame(all_data)
        
        print("\n" + "=" * 70)
        print("✅ DATASET GENERATION COMPLETE")
        print("=" * 70)
        print(f"  Total Samples: {len(df):,}")
        print(f"  Total Missions: {df['mission_id'].nunique()}")
        print(f"  Emergency Cases: {df['emergency_status'].sum():,} ({df['emergency_status'].mean()*100:.2f}%)")
        print(f"  Depth Range: {df['depth'].min():.1f}m to {df['depth'].max():.1f}m")
        print(f"  Safety Score Avg: {df['safety_score'].mean():.1f}")
        
        return df
    
    def save_dataset(self, df: pd.DataFrame, filepath: str = None):
        """Save dataset to CSV"""
        if filepath is None:
            filepath = os.path.join('data', 'submarine_training_data.csv')
        
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        df.to_csv(filepath, index=False)
        print(f"\n💾 Dataset saved to: {filepath}")
        return filepath


def main():
    """Main function to generate dataset"""
    print("=" * 70)
    print("🚢 SUBMARINE DATA GENERATOR")
    print("=" * 70)
    
    # User Input
    try:
        user_input = input("\nEnter number of missions to generate [default: 25]: ").strip()
        n_missions = int(user_input) if user_input else 25
    except ValueError:
        print("Invalid input. Using default: 25")
        n_missions = 25
        
    generator = MissionDataGenerator()
    dataset = generator.generate_dataset(n_missions=n_missions)
    generator.save_dataset(dataset)
    
    print("\n📊 Sample Data:")
    print(dataset.head())
    
    print("\n📊 Statistics by Mission Type:")
    print(dataset.groupby('mission_type').agg({
        'depth': 'mean',
        'speed': 'mean',
        'hull_stress': 'max',
        'emergency_status': 'sum'
    }).round(2))
    
    return dataset


if __name__ == "__main__":
    dataset = main()
