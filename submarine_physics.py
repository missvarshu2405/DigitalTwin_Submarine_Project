"""
FILE 1: SUBMARINE PHYSICS ENGINE
Advanced submarine physics simulation with real naval parameters
"""

import numpy as np
from typing import Dict, List

class SubmarinePhysics:
    """Advanced submarine physics simulator"""
    
    def __init__(self):
        # Physical constants
        self.WATER_DENSITY = 1025  # kg/m³
        self.GRAVITY = 9.81
        self.MAX_DEPTH = 500
        self.hull_thickness = 0.075
        
        # Submarine specs
        self.length = 115
        self.diameter = 10
        self.max_speed = 25
        self.fuel_capacity = 100
        
        self.reset_state()
    
    def reset_state(self):
        """Initialize submarine state"""
        self.state = {
            'depth': 0.0, 'speed': 0.0, 'pitch': 0.0, 'yaw': 0.0,
            'fuel': 100.0, 'hull_stress': 0.0, 'engine_temp': 25.0,
            'reactor_temp': 280.0, 'oxygen': 100.0, 'battery': 100.0,
            'ballast': 50.0, 'hull_integrity': 100.0, 'sonar_signal': 0.0,
            'reactor_power_output': 0.0, 'position_x': 0.0, 'position_y': 0.0,
            'vertical_speed': 0.0, 'time': 0.0
        }
        return self.state
    
    def calculate_hull_stress(self, depth: float) -> float:
        """Calculate hull stress (MPa)"""
        pressure = (101325 + self.WATER_DENSITY * self.GRAVITY * depth) / 1e6
        radius = self.diameter / 2
        stress = (pressure * 1e6 * radius) / self.hull_thickness / 1e6
        return stress * 1.2  # Safety factor
    
    def update(self, control_depth: float, control_speed: float, 
               control_pitch: float = 0.0, dt: float = 1.0) -> Dict:
        """Main update function"""
        
        # Clamp inputs
        control_depth = np.clip(control_depth, 0, self.MAX_DEPTH)
        control_speed = np.clip(control_speed, 0, self.max_speed)
        control_pitch = np.clip(control_pitch, -15, 15)
        
        # Depth control
        depth_error = control_depth - self.state['depth']
        if abs(depth_error) > 5:
            self.state['ballast'] += (2 if depth_error > 0 else -2) * dt
        self.state['ballast'] = np.clip(self.state['ballast'], 0, 100)
        
        # Vertical speed
        buoyancy_effect = (50 - self.state['ballast']) * 0.2
        self.state['vertical_speed'] = -buoyancy_effect
        self.state['depth'] += self.state['vertical_speed'] * dt
        self.state['depth'] = np.clip(self.state['depth'], 0, 600)
        
        # Pitch control
        pitch_error = control_pitch - self.state['pitch']
        self.state['pitch'] += 0.3 * pitch_error * dt
        self.state['pitch'] = np.clip(self.state['pitch'], -15, 15)
        
        # Speed control
        speed_error = control_speed - self.state['speed']
        self.state['speed'] += 0.2 * speed_error * dt
        self.state['speed'] = np.clip(self.state['speed'], 0, self.max_speed)
        
        # Reactor power
        power_demand = (self.state['speed'] / self.max_speed) * 100
        self.state['reactor_power_output'] += 0.1 * (power_demand - self.state['reactor_power_output']) * dt
        self.state['reactor_power_output'] = np.clip(self.state['reactor_power_output'], 10, 100)
        
        # Position
        speed_ms = self.state['speed'] * 0.514444
        self.state['position_x'] += speed_ms * np.cos(np.radians(self.state['yaw'])) * dt
        self.state['position_y'] += speed_ms * np.sin(np.radians(self.state['yaw'])) * dt
        
        # Hull stress
        self.state['hull_stress'] = self.calculate_hull_stress(self.state['depth'])
        
        # Hull integrity
        if self.state['hull_stress'] > 200:
            self.state['hull_integrity'] -= (self.state['hull_stress'] - 200) * 0.01 * dt
        else:
            self.state['hull_integrity'] = min(100, self.state['hull_integrity'] + 0.01 * dt)
        
        # Engine temperature
        heating = self.state['speed'] * 0.5
        cooling = (self.state['engine_temp'] - 25) * 0.1
        self.state['engine_temp'] += (heating - cooling) * dt
        self.state['engine_temp'] = np.clip(self.state['engine_temp'], 25, 200)
        
        # Power consumption
        base_load = 2.0 * (dt / 3600)
        propulsion_load = (self.state['speed'] / self.max_speed) * 5.0 * (dt / 3600)
        if self.state['reactor_power_output'] > 50:
            self.state['battery'] = min(100, self.state['battery'] + 0.1 * dt)
        else:
            self.state['battery'] -= (base_load + propulsion_load)
        self.state['battery'] = max(0, self.state['battery'])
        
        # Fuel
        fuel_consumption = 0.01 * self.state['reactor_power_output'] * (dt / 3600)
        self.state['fuel'] -= fuel_consumption
        self.state['fuel'] = max(0, self.state['fuel'])
        
        # Oxygen
        consumption_rate = 0.05 * (dt / 3600)
        generation_rate = 0.1 * (dt / 3600) if self.state['reactor_power_output'] > 30 else 0
        self.state['oxygen'] += generation_rate - consumption_rate
        self.state['oxygen'] = np.clip(self.state['oxygen'], 0, 100)
        
        # Sensors
        self.state['sonar_signal'] = (50 + self.state['speed'] * 2 + 
                                      self.state['depth'] * 0.05 + np.random.normal(0, 5))
        
        # Time
        self.state['time'] += dt
        
        return self.state.copy()
    
    def get_safety_score(self) -> float:
        """Calculate safety score (0-100)"""
        scores = [
            max(0, 100 - (self.state['hull_stress'] / 400) * 100),
            self.state['hull_integrity'],
            max(0, 100 - ((self.state['engine_temp'] - 25) / 175) * 100),
            self.state['fuel'],
            self.state['oxygen'],
            self.state['battery'],
            max(0, 100 - (self.state['depth'] / self.MAX_DEPTH) * 80)
        ]
        return np.mean(scores)
    
    def check_critical_alerts(self) -> List[str]:
        """Return critical alerts"""
        alerts = []
        if self.state['hull_stress'] > 400:
            alerts.append("🚨 CRITICAL: Hull stress dangerous!")
        if self.state['hull_integrity'] < 50:
            alerts.append("🚨 CRITICAL: Hull integrity compromised!")
        if self.state['engine_temp'] > 150:
            alerts.append("🔥 CRITICAL: Engine overheating!")
        if self.state['fuel'] < 10:
            alerts.append("⛽ CRITICAL: Fuel critically low!")
        if self.state['oxygen'] < 20:
            alerts.append("💨 CRITICAL: Oxygen critically low!")
        if self.state['battery'] < 10:
            alerts.append("🔋 CRITICAL: Battery critically low!")
        return alerts

if __name__ == "__main__":
    print("Testing Submarine Physics Engine...")
    sub = SubmarinePhysics()
    for i in range(10):
        state = sub.update(control_depth=200, control_speed=15, dt=1.0)
        print(f"t={state['time']:.0f}s | Depth={state['depth']:.1f}m | "
              f"Stress={state['hull_stress']:.1f}MPa | Safety={sub.get_safety_score():.1f}%")
    print("✅ Physics engine working!")
