"""
ULTIMATE SUBMARINE TACTICAL COMMAND CENTER - FINAL VERSION
=====================================================================
✓ Dynamic Real-Time Updates
✓ Realistic 3D Submarine Model
✓ Professional Radar Sweep Animation
✓ Meaningful Terrain Mapping with Legends
✓ Fixed Power Distribution
✓ OPTIMIZED TYPOGRAPHY & FONTS
✓ All Systems Operational
=====================================================================
"""

import numpy as np
import pandas as pd
import os
import webbrowser
import json


def run_simulation():
    """Execute comprehensive submarine mission simulation"""
    print("\n" + "="*70)
    print("🌊 SUBMARINE TACTICAL SIMULATION - MISSION BRIEFING")
    print("="*70)
    print("⚓ Initializing virtual submarine systems...")
    print("📊 Generating realistic mission data...")
    
    duration = 250
    np.random.seed(42)
    
    # Initialize telemetry arrays
    time = np.arange(duration)
    depth = np.zeros(duration)
    speed = np.zeros(duration)
    engine_temp = np.zeros(duration)
    hull_stress = np.zeros(duration)
    fuel = np.zeros(duration)
    oxygen = np.zeros(duration)
    battery = np.zeros(duration)
    position_x = np.zeros(duration)
    position_y = np.zeros(duration)
    sonar_signal = np.zeros(duration)
    radar_contact = np.zeros(duration)
    
    # Initial mission parameters
    depth[0] = 50
    speed[0] = 15
    engine_temp[0] = 65
    hull_stress[0] = 35
    fuel[0] = 100
    oxygen[0] = 100
    battery[0] = 100
    position_x[0] = 0
    position_y[0] = 0
    
    # Advanced simulation with realistic physics
    for i in range(1, duration):
        # Depth profile with realistic dive patterns
        depth[i] = 180 + 90 * np.sin(i / 35) + 30 * np.sin(i / 15) + np.random.normal(0, 4)
        depth[i] = max(10, min(350, depth[i]))
        
        # Speed variations based on mission phase
        speed[i] = 16 + 6 * np.sin(i / 25) + 3 * np.cos(i / 12) + np.random.normal(0, 0.8)
        speed[i] = max(8, min(32, speed[i]))
        
        # Engine temperature correlated with speed and depth
        engine_temp[i] = 65 + speed[i] * 1.3 + depth[i] * 0.05 + np.random.normal(0, 2.5)
        engine_temp[i] = max(55, min(105, engine_temp[i]))
        
        # Hull stress from depth pressure
        hull_stress[i] = 35 + depth[i] * 0.38 + np.random.normal(0, 7)
        hull_stress[i] = max(20, min(180, hull_stress[i]))
        
        # Resource depletion
        fuel[i] = max(0, fuel[i-1] - 0.18 - speed[i] * 0.015)
        oxygen[i] = max(0, oxygen[i-1] - 0.12 - depth[i] * 0.0003)
        battery[i] = max(0, battery[i-1] - 0.08 - depth[i] * 0.0008)
        
        # Navigation tracking
        angle = i / 55 + np.sin(i / 40) * 0.3
        position_x[i] = position_x[i-1] + speed[i] * np.cos(angle) * 0.12
        position_y[i] = position_y[i-1] + speed[i] * np.sin(angle) * 0.12
        
        # Sonar ping simulation
        sonar_signal[i] = np.sin(i * 0.5) * (1 + 0.3 * np.random.random())
        
        # Radar contact strength
        radar_contact[i] = abs(np.sin(i / 20)) * 100 + np.random.normal(0, 10)
    
    # Create comprehensive DataFrame
    df = pd.DataFrame({
        'time': time,
        'depth': depth,
        'speed': speed,
        'engine_temp': engine_temp,
        'hull_stress': hull_stress,
        'fuel': fuel,
        'oxygen': oxygen,
        'battery': battery,
        'position_x': position_x,
        'position_y': position_y,
        'sonar_signal': sonar_signal,
        'radar_contact': radar_contact
    })
    
    # Save mission data
    os.makedirs('outputs', exist_ok=True)
    csv_path = 'outputs/submarine_mission_data.csv'
    df.to_csv(csv_path, index=False)
    
    print(f"✅ Mission simulation complete!")
    print(f"📁 Data logged to: {csv_path}")
    print(f"📊 Total data points: {len(df)}")
    print(f"⏱️  Mission duration: {duration} time units")
    print("="*70 + "\n")
    
    return df


def generate_enhanced_dashboard(df):
    """Generate the ultimate tactical command dashboard with optimized fonts"""
    
    print("🎨 GENERATING ULTRA-ENHANCED TACTICAL COMMAND INTERFACE...")
    print("   ├─ Building HTML structure...")
    print("   ├─ Embedding mission data...")
    print("   ├─ Configuring dynamic visualizations...")
    print("   ├─ Implementing radar sweep animation...")
    print("   ├─ Optimizing typography & fonts...")
    print("   └─ Finalizing realistic 3D submarine...")
    
    # Convert data to JSON for embedding
    mission_data_json = df.to_json(orient='records')
    
    html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>⚓ SUBMARINE TACTICAL COMMAND - ULTRA ENHANCED HUD</title>
    
    <!-- EXTERNAL DEPENDENCIES -->
    <script src="https://cdn.plot.ly/plotly-2.27.0.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    
    <!-- OPTIMIZED FONTS -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&family=Saira:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
    
    <style>
        /* ===== CORE RESET & VARIABLES ===== */
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        :root {
            /* Naval Color Palette */
            --ocean-black: #0a0e14;
            --deep-navy: #0d1117;
            --panel-dark: #131920;
            --border-blue: #1c2938;
            --grid-line: #1a2332;
            
            /* Accent Colors */
            --neon-cyan: #00e5ff;
            --electric-blue: #0091ea;
            --sonar-green: #00ff41;
            --radar-green: #39ff14;
            --warning-amber: #ffa726;
            --alert-red: #ff1744;
            --status-gold: #ffd700;
            
            /* Text Colors */
            --text-primary: #e0e8f0;
            --text-secondary: #8b9dc3;
            --text-dim: #5a6b82;
            
            /* Effects */
            --glow-cyan: 0 0 20px rgba(0, 229, 255, 0.4);
            --glow-green: 0 0 20px rgba(0, 255, 65, 0.4);
            --shadow-deep: 0 10px 40px rgba(0, 0, 0, 0.6);
            
            /* Typography */
            --font-display: 'Saira', sans-serif;
            --font-body: 'Inter', sans-serif;
            --font-mono: 'JetBrains Mono', monospace;
        }
        
        /* ===== BODY & BACKGROUND ===== */
        body {
            font-family: var(--font-body);
            background: linear-gradient(135deg, var(--ocean-black) 0%, var(--deep-navy) 50%, #000510 100%);
            color: var(--text-primary);
            min-height: 100vh;
            overflow-x: hidden;
            position: relative;
            font-size: 15px;
            line-height: 1.5;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }
        
        /* Animated Grid Background */
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background-image: 
                linear-gradient(rgba(28, 41, 56, 0.3) 1px, transparent 1px),
                linear-gradient(90deg, rgba(28, 41, 56, 0.3) 1px, transparent 1px);
            background-size: 50px 50px;
            pointer-events: none;
            z-index: 0;
            animation: gridPulse 8s ease-in-out infinite;
        }
        
        @keyframes gridPulse {
            0%, 100% { opacity: 0.2; }
            50% { opacity: 0.4; }
        }
        
        /* Scanline Effect */
        body::after {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 4px;
            background: linear-gradient(90deg, 
                transparent 0%,
                var(--neon-cyan) 30%,
                var(--neon-cyan) 70%,
                transparent 100%);
            box-shadow: var(--glow-cyan);
            animation: scanline 6s linear infinite;
            z-index: 9999;
            pointer-events: none;
            opacity: 0.6;
        }
        
        @keyframes scanline {
            0% { top: 0; opacity: 0; }
            5% { opacity: 0.6; }
            95% { opacity: 0.6; }
            100% { top: 100%; opacity: 0; }
        }
        
        /* ===== MAIN CONTAINER ===== */
        .tactical-container {
            position: relative;
            z-index: 10;
            max-width: 1920px;
            margin: 0 auto;
            padding: 20px;
        }
        
        /* ===== HEADER SECTION ===== */
        .command-header {
            text-align: center;
            padding: 30px 0;
            margin-bottom: 25px;
            background: linear-gradient(180deg, 
                rgba(0, 229, 255, 0.08) 0%,
                rgba(0, 229, 255, 0.02) 50%,
                transparent 100%);
            border-bottom: 2px solid var(--neon-cyan);
            border-top: 1px solid var(--border-blue);
            box-shadow: var(--glow-cyan), var(--shadow-deep);
            position: relative;
            overflow: hidden;
        }
        
        .command-header::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 200%;
            height: 100%;
            background: linear-gradient(90deg,
                transparent 0%,
                rgba(0, 229, 255, 0.1) 50%,
                transparent 100%);
            animation: headerShimmer 8s ease-in-out infinite;
        }
        
        @keyframes headerShimmer {
            0%, 100% { left: -100%; }
            50% { left: 100%; }
        }
        
        .command-title {
            font-family: var(--font-display);
            font-size: 3.2em;
            font-weight: 900;
            letter-spacing: 0.15em;
            text-transform: uppercase;
            color: var(--neon-cyan);
            text-shadow: 
                0 0 10px var(--neon-cyan),
                0 0 20px var(--neon-cyan),
                0 0 40px rgba(0, 229, 255, 0.5),
                0 0 80px rgba(0, 229, 255, 0.3);
            margin-bottom: 12px;
            position: relative;
            z-index: 1;
            animation: titlePulse 4s ease-in-out infinite;
        }
        
        @keyframes titlePulse {
            0%, 100% {
                text-shadow: 
                    0 0 10px var(--neon-cyan),
                    0 0 20px var(--neon-cyan),
                    0 0 40px rgba(0, 229, 255, 0.5);
            }
            50% {
                text-shadow: 
                    0 0 20px var(--neon-cyan),
                    0 0 40px var(--neon-cyan),
                    0 0 60px rgba(0, 229, 255, 0.8),
                    0 0 100px rgba(0, 229, 255, 0.4);
            }
        }
        
        .command-subtitle {
            font-family: var(--font-display);
            font-size: 1.15em;
            font-weight: 600;
            letter-spacing: 0.25em;
            color: var(--text-secondary);
            text-transform: uppercase;
            position: relative;
            z-index: 1;
        }
        
        /* ===== STATUS BAR ===== */
        .status-bar {
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 14px;
            margin-bottom: 25px;
            padding: 20px;
            background: rgba(19, 25, 32, 0.9);
            border: 1px solid var(--border-blue);
            border-radius: 4px;
            box-shadow: var(--shadow-deep);
        }
        
        .status-item {
            text-align: center;
            padding: 14px 10px;
            background: linear-gradient(135deg, 
                rgba(0, 145, 234, 0.05) 0%,
                rgba(0, 229, 255, 0.02) 100%);
            border: 1px solid var(--grid-line);
            border-left: 3px solid var(--electric-blue);
            border-radius: 3px;
            transition: all 0.3s ease;
        }
        
        .status-item:hover {
            border-left-color: var(--neon-cyan);
            background: linear-gradient(135deg, 
                rgba(0, 229, 255, 0.1) 0%,
                rgba(0, 145, 234, 0.05) 100%);
            transform: translateY(-2px);
            box-shadow: 0 4px 15px rgba(0, 229, 255, 0.2);
        }
        
        .status-label {
            font-family: var(--font-body);
            font-size: 0.7em;
            font-weight: 700;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            color: var(--text-dim);
            margin-bottom: 8px;
        }
        
        .status-value {
            font-family: var(--font-mono);
            font-size: 1.5em;
            font-weight: 700;
            color: var(--neon-cyan);
            text-shadow: 0 0 10px rgba(0, 229, 255, 0.5);
            letter-spacing: 0.05em;
        }
        
        .status-value.alert {
            color: var(--alert-red);
            animation: alertBlink 1s ease-in-out infinite;
        }
        
        @keyframes alertBlink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.4; }
        }
        
        /* ===== DASHBOARD GRID ===== */
        .dashboard-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 18px;
            margin-bottom: 25px;
        }
        
        /* ===== PANEL SYSTEM ===== */
        .tactical-panel {
            background: linear-gradient(135deg,
                rgba(19, 25, 32, 0.95) 0%,
                rgba(13, 17, 23, 0.95) 100%);
            border: 1px solid var(--border-blue);
            border-radius: 6px;
            padding: 18px;
            position: relative;
            overflow: hidden;
            box-shadow: var(--shadow-deep);
            transition: all 0.3s ease;
        }
        
        .tactical-panel::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 2px;
            background: linear-gradient(90deg,
                transparent 0%,
                var(--electric-blue) 50%,
                transparent 100%);
            animation: panelScan 3s linear infinite;
        }
        
        @keyframes panelScan {
            0% { opacity: 0.3; transform: translateX(-100%); }
            50% { opacity: 1; }
            100% { opacity: 0.3; transform: translateX(100%); }
        }
        
        .tactical-panel:hover {
            border-color: var(--neon-cyan);
            box-shadow: 
                0 0 30px rgba(0, 229, 255, 0.15),
                var(--shadow-deep);
            transform: translateY(-2px);
        }
        
        .tactical-panel::after {
            content: '';
            position: absolute;
            top: 12px;
            right: 12px;
            width: 15px;
            height: 15px;
            border: 2px solid var(--neon-cyan);
            border-left: none;
            border-bottom: none;
            opacity: 0.4;
        }
        
        .panel-title {
            font-family: var(--font-display);
            font-size: 0.9em;
            font-weight: 800;
            letter-spacing: 0.15em;
            text-transform: uppercase;
            color: var(--neon-cyan);
            margin-bottom: 14px;
            padding-bottom: 10px;
            border-bottom: 1px solid var(--grid-line);
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .panel-title::before {
            content: '◆';
            color: var(--electric-blue);
            font-size: 1.3em;
        }
        
        /* Panel Size Variants */
        .panel-2col { grid-column: span 2; }
        .panel-3col { grid-column: span 3; }
        .panel-4col { grid-column: span 4; }
        .panel-tall { min-height: 500px; }
        
        /* ===== CHART CONTAINERS ===== */
        .chart-container {
            width: 100%;
            height: 280px;
            position: relative;
            background: radial-gradient(ellipse at center,
                rgba(0, 145, 234, 0.03) 0%,
                rgba(10, 14, 20, 0.8) 70%);
            border-radius: 4px;
        }
        
        .chart-container-large {
            height: 400px;
        }
        
        .chart-container-small {
            height: 220px;
        }
        
        /* ===== 3D SUBMARINE VIEWER ===== */
        #submarine-3d-viewer {
            width: 100%;
            height: 450px;
            background: radial-gradient(ellipse at center,
                rgba(0, 145, 234, 0.08) 0%,
                rgba(10, 14, 20, 0.95) 70%);
            border-radius: 4px;
            position: relative;
            overflow: hidden;
        }
        
        #submarine-3d-viewer::after {
            content: 'LIVE 3D SCAN';
            font-family: var(--font-mono);
            position: absolute;
            top: 10px;
            right: 10px;
            font-size: 0.65em;
            font-weight: 600;
            color: var(--sonar-green);
            background: rgba(0, 0, 0, 0.7);
            padding: 5px 12px;
            border-radius: 2px;
            border: 1px solid var(--sonar-green);
            letter-spacing: 0.15em;
            z-index: 10;
        }
        
        /* ===== METRICS GRID ===== */
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 14px;
        }
        
        .metric-card {
            background: linear-gradient(135deg,
                rgba(0, 145, 234, 0.05) 0%,
                rgba(0, 0, 0, 0.3) 100%);
            border: 1px solid var(--grid-line);
            border-left: 3px solid var(--electric-blue);
            padding: 16px;
            border-radius: 3px;
            transition: all 0.3s ease;
        }
        
        .metric-card:hover {
            border-left-color: var(--neon-cyan);
            transform: translateX(2px);
            box-shadow: -3px 0 15px rgba(0, 229, 255, 0.2);
        }
        
        .metric-label {
            font-family: var(--font-body);
            font-size: 0.7em;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: var(--text-dim);
            margin-bottom: 8px;
        }
        
        .metric-value {
            font-family: var(--font-mono);
            font-size: 1.7em;
            font-weight: 700;
            color: var(--sonar-green);
            text-shadow: 0 0 10px rgba(0, 255, 65, 0.5);
            letter-spacing: 0.02em;
        }
        
        .metric-unit {
            font-size: 0.5em;
            color: var(--text-secondary);
            margin-left: 5px;
            font-weight: 500;
            letter-spacing: 0.05em;
        }
        
        /* Color variants */
        .metric-warning { color: var(--warning-amber); }
        .metric-critical { color: var(--alert-red); }
        .metric-normal { color: var(--sonar-green); }
        .metric-info { color: var(--neon-cyan); }
        
        /* ===== 3D VESSEL OVERLAYS ===== */
        #submarine-3d-viewer {
            position: relative;
            overflow: hidden;
        }
        
        .vessel-overlay {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 100;
            font-family: var(--font-display);
        }
        
        .telemetry-dashboard {
            position: absolute;
            top: 15px;
            right: 15px;
            background: rgba(5, 10, 20, 0.8);
            border: 1px solid var(--electric-blue);
            padding: 12px;
            border-radius: 4px;
            min-width: 150px;
            box-shadow: 0 0 15px rgba(0, 217, 255, 0.2);
        }
        
        .telemetry-title {
            font-size: 0.7em;
            color: var(--text-secondary);
            margin-bottom: 8px;
            letter-spacing: 2px;
            border-bottom: 1px solid var(--border-blue);
            padding-bottom: 4px;
        }
        
        .telemetry-item {
            display: flex;
            justify-content: space-between;
            font-size: 11px;
            margin-bottom: 5px;
            color: var(--neon-cyan);
        }
        
        .telemetry-value {
            color: white;
            font-weight: 700;
        }
        
        .vessel-label {
            position: absolute;
            font-size: 9px;
            color: var(--neon-cyan);
            text-transform: uppercase;
            border-left: 2px solid var(--neon-cyan);
            padding: 2px 8px;
            background: rgba(0, 217, 255, 0.05);
            letter-spacing: 1px;
            white-space: nowrap;
        }
        
        #label-sonar { top: 75%; left: 70%; }
        #label-command { top: 25%; left: 50%; }
        #label-prop { top: 75%; left: 15%; }
        
        /* ===== DIAGNOSTIC OVERLAY ===== */
        .diagnostic-overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(135deg, var(--ocean-black) 0%, var(--deep-navy) 100%);
            z-index: 10000;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }
        
        .diag-title {
            font-family: var(--font-display);
            font-size: 2.2em;
            font-weight: 900;
            letter-spacing: 0.2em;
            color: var(--neon-cyan);
            text-shadow: var(--glow-cyan);
            margin-bottom: 30px;
            animation: diagPulse 2s ease-in-out infinite;
        }
        
        @keyframes diagPulse {
            0%, 100% { opacity: 0.7; }
            50% { opacity: 1; }
        }
        
        .diag-status {
            font-family: var(--font-body);
            font-size: 0.95em;
            font-weight: 500;
            color: var(--text-secondary);
            letter-spacing: 0.1em;
            margin-bottom: 15px;
        }
        
        .diag-progress {
            width: 400px;
            height: 3px;
            background: var(--border-blue);
            border-radius: 2px;
            overflow: hidden;
            margin: 20px 0;
        }
        
        .diag-progress-bar {
            height: 100%;
            background: linear-gradient(90deg, var(--electric-blue), var(--neon-cyan));
            width: 0%;
            animation: loadingBar 3s ease-in-out forwards;
            box-shadow: var(--glow-cyan);
        }
        
        @keyframes loadingBar {
            0% { width: 0%; }
            100% { width: 100%; }
        }
        
        .diag-btn {
            margin-top: 40px;
            padding: 14px 35px;
            background: transparent;
            border: 2px solid var(--neon-cyan);
            color: var(--neon-cyan);
            font-family: var(--font-display);
            font-size: 0.9em;
            font-weight: 700;
            letter-spacing: 0.15em;
            cursor: pointer;
            border-radius: 3px;
            transition: all 0.3s ease;
            text-transform: uppercase;
        }
        
        .diag-btn:hover {
            background: var(--neon-cyan);
            color: var(--ocean-black);
            box-shadow: var(--glow-cyan);
            transform: translateY(-2px);
        }
        
        /* ===== RESPONSIVE DESIGN ===== */
        @media (max-width: 1600px) {
            .dashboard-grid {
                grid-template-columns: repeat(3, 1fr);
            }
            .panel-4col {
                grid-column: span 3;
            }
        }
        
        @media (max-width: 1200px) {
            .dashboard-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            .panel-2col, .panel-3col, .panel-4col {
                grid-column: span 2;
            }
            .metrics-grid {
                grid-template-columns: repeat(3, 1fr);
            }
            .status-bar {
                grid-template-columns: repeat(3, 1fr);
            }
        }
        
        @media (max-width: 768px) {
            body {
                font-size: 14px;
            }
            .dashboard-grid {
                grid-template-columns: 1fr;
            }
            .panel-2col, .panel-3col, .panel-4col {
                grid-column: span 1;
            }
            .metrics-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            .status-bar {
                grid-template-columns: repeat(2, 1fr);
            }
            .command-title {
                font-size: 2em;
                letter-spacing: 0.1em;
            }
            .command-subtitle {
                font-size: 0.95em;
                letter-spacing: 0.15em;
            }
        }
        
        /* ===== UTILITY CLASSES ===== */
        .hidden { display: none !important; }
        .fade-in {
            animation: fadeIn 0.5s ease-in;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
    </style>
</head>
<body>
    <!-- DIAGNOSTIC OVERLAY -->
    <div class="diagnostic-overlay" id="diagnostic-overlay">
        <div class="diag-title">⚓ TACTICAL SYSTEMS</div>
        <div class="diag-status" id="diag-status">Initializing Command Interface...</div>
        <div class="diag-progress">
            <div class="diag-progress-bar"></div>
        </div>
        <div class="diag-status" id="diag-health" style="font-size: 0.75em; margin-top: 20px;">
            System Check: Pending...
        </div>
        <button class="diag-btn" onclick="forceEnter()">MANUAL OVERRIDE</button>
    </div>

    <!-- MAIN TACTICAL INTERFACE -->
    <div class="tactical-container">
        <!-- HEADER -->
        <header class="command-header">
            <h1 class="command-title">⚓ TACTICAL COMMAND</h1>
            <div class="command-subtitle">SUBMARINE OPERATIONS CENTER</div>
        </header>

        <!-- STATUS BAR -->
        <div class="status-bar">
            <div class="status-item">
                <div class="status-label">System Status</div>
                <div class="status-value" id="system-status">OPERATIONAL</div>
            </div>
            <div class="status-item">
                <div class="status-label">Mission Time</div>
                <div class="status-value" id="mission-timer">00:00:00</div>
            </div>
            <div class="status-item">
                <div class="status-label">Current Depth</div>
                <div class="status-value" id="current-depth">0.0 M</div>
            </div>
            <div class="status-item">
                <div class="status-label">Current Speed</div>
                <div class="status-value" id="current-speed">0.0 KTS</div>
            </div>
            <div class="status-item">
                <div class="status-label">Hull Integrity</div>
                <div class="status-value" id="hull-integrity">100%</div>
            </div>
            <div class="status-item">
                <div class="status-label">Threat Level</div>
                <div class="status-value" style="color: var(--sonar-green);">CLEAR</div>
            </div>
        </div>

        <!-- MAIN DASHBOARD GRID -->
        <div class="dashboard-grid">
            <!-- 3D SUBMARINE MODEL - ENHANCED & LARGER -->
            <div class="tactical-panel panel-2col panel-tall">
                <div class="panel-title">Virtual Vessel Scan</div>
                <div id="submarine-3d-viewer">
                    <div class="vessel-overlay">
                        <div class="telemetry-dashboard">
                            <div class="telemetry-title">ATTITUDE TELEMETRY</div>
                            <div class="telemetry-item"><span>YAW:</span> <span id="vessel-yaw" class="telemetry-value">0.0°</span></div>
                            <div class="telemetry-item"><span>PITCH:</span> <span id="vessel-pitch" class="telemetry-value">0.0°</span></div>
                            <div class="telemetry-item"><span>ROLL:</span> <span id="vessel-roll" class="telemetry-value">0.0°</span></div>
                            <div class="telemetry-item" style="margin-top: 5px; opacity: 0.7;"><span>SYNC:</span> <span class="telemetry-value">1:1 REALTIME</span></div>
                        </div>
                        <div id="label-sonar" class="vessel-label">FORW_SONAR_ARRAY</div>
                        <div id="label-command" class="vessel-label">CNTRL_COMMAND_DECK</div>
                        <div id="label-prop" class="vessel-label">PROPULSION_BRASS_UNIT</div>
                    </div>
                </div>
            </div>

            <!-- SONAR DISPLAY - DYNAMIC -->
            <div class="tactical-panel">
                <div class="panel-title">Sonar Array</div>
                <div id="sonar-display" class="chart-container-small"></div>
            </div>

            <!-- RADAR/TACTICAL MAP - REALISTIC SWEEP -->
            <div class="tactical-panel">
                <div class="panel-title">Radar Sweep</div>
                <div id="radar-display" class="chart-container-small"></div>
            </div>

            <!-- DEPTH PROFILE - DYNAMIC -->
            <div class="tactical-panel">
                <div class="panel-title">Depth Profile</div>
                <div id="depth-chart" class="chart-container-small"></div>
            </div>

            <!-- ENGINE MONITORING - DYNAMIC -->
            <div class="tactical-panel">
                <div class="panel-title">Engine Thermal</div>
                <div id="engine-chart" class="chart-container-small"></div>
            </div>

            <!-- HULL STRESS - DYNAMIC -->
            <div class="tactical-panel">
                <div class="panel-title">Hull Stress Analysis</div>
                <div id="hull-chart" class="chart-container-small"></div>
            </div>

            <!-- NAVIGATION TRACK - DYNAMIC -->
            <div class="tactical-panel">
                <div class="panel-title">Navigation Track</div>
                <div id="nav-chart" class="chart-container-small"></div>
            </div>

            <!-- TERRAIN MAPPING - ENHANCED WITH LEGENDS -->
            <div class="tactical-panel panel-2col">
                <div class="panel-title">Seafloor Terrain Map</div>
                <div id="terrain-map" class="chart-container"></div>
            </div>

            <!-- POWER SYSTEMS - FIXED -->
            <div class="tactical-panel">
                <div class="panel-title">Power Distribution</div>
                <div id="power-chart" class="chart-container-small"></div>
            </div>

            <!-- RESOURCE STATUS - DYNAMIC -->
            <div class="tactical-panel">
                <div class="panel-title">Resource Monitor</div>
                <div id="resource-chart" class="chart-container-small"></div>
            </div>

            <!-- CRITICAL METRICS -->
            <div class="tactical-panel panel-4col">
                <div class="panel-title">Critical System Metrics</div>
                <div class="metrics-grid" id="metrics-display"></div>
            </div>
        </div>
    </div>

    <script>
        // ===== EMBEDDED MISSION DATA =====
        const MISSION_DATA = ''' + mission_data_json + ''';
        
        // ===== GLOBAL STATE =====
        let currentDataIndex = 0;
        let radarAngle = 0;
        let animationFrameId = null;
        
        // ===== COLOR SCHEME (NAVY TACTICAL) =====
        const COLORS = {
            bg: '#050a14',
            panel: '#0d1624',
            grid: '#1e2f47',
            cyan: '#00d9ff',
            blue: '#007bff',
            neon: '#39ff14',
            navy: '#001a35',
            amber: '#ffb300',
            red: '#ff3d00',
            text: '#e1f5fe'
        };
        
        // ===== PLOTLY CONFIGURATION =====
        const chartLayout = {
            paper_bgcolor: 'rgba(0,0,0,0)',
            plot_bgcolor: 'rgba(0,0,0,0)',
            font: {
                family: 'JetBrains Mono, monospace',
                size: 10,
                color: COLORS.text
            },
            margin: { l: 40, r: 15, t: 15, b: 35 },
            xaxis: {
                showgrid: true,
                gridcolor: COLORS.grid,
                gridwidth: 0.5,
                zeroline: false,
                tickfont: { size: 9 }
            },
            yaxis: {
                showgrid: true,
                gridcolor: COLORS.grid,
                gridwidth: 0.5,
                zeroline: false,
                tickfont: { size: 9 }
            },
            showlegend: false
        };
        
        const chartConfig = {
            responsive: true,
            displayModeBar: false
        };
        
        // ===== FORCE ENTER FUNCTION =====
        function forceEnter() {
            document.getElementById('diagnostic-overlay').classList.add('hidden');
        }
        
        // ===== INITIALIZATION =====
        async function initializeTacticalSystems() {
            const diagStatus = document.getElementById('diag-status');
            const diagHealth = document.getElementById('diag-health');
            
            // Check library availability
            const plotlyReady = typeof Plotly !== 'undefined';
            const threeReady = typeof THREE !== 'undefined';
            
            diagHealth.innerHTML = `
                Plotly.js: <span style="color: ${plotlyReady ? COLORS.green : COLORS.red}">[${plotlyReady ? 'ONLINE' : 'OFFLINE'}]</span><br>
                Three.js: <span style="color: ${threeReady ? COLORS.green : COLORS.red}">[${threeReady ? 'ONLINE' : 'OFFLINE'}]</span>
            `;
            
            if (!plotlyReady || !threeReady) {
                diagStatus.textContent = 'Waiting for dependencies...';
                diagHealth.innerHTML += '<br><br>Retrying in 2 seconds...';
                setTimeout(initializeTacticalSystems, 2000);
                return;
            }
            
            try {
                diagStatus.textContent = 'Rendering tactical displays...';
                
                // Render all visualizations
                await Promise.all([
                    renderDepthChart(),
                    renderEngineChart(),
                    renderHullChart(),
                    renderNavChart(),
                    renderSonarDisplay(),
                    renderRadarDisplay(),
                    renderTerrainMap(),
                    renderPowerChart(),
                    renderResourceChart()
                ]);
                
                diagStatus.textContent = 'Initializing 3D systems...';
                init3DSubmarine();
                
                diagStatus.textContent = 'Loading metrics...';
                updateMetrics();
                updateStatusBar();
                startMissionTimer();
                
                diagStatus.textContent = 'Starting real-time updates...';
                startDynamicUpdates();
                
                diagStatus.textContent = 'Systems online!';
                
                // Auto-hide diagnostic overlay
                setTimeout(() => {
                    document.getElementById('diagnostic-overlay').classList.add('hidden');
                }, 1000);
                
            } catch (error) {
                console.error('Initialization error:', error);
                diagStatus.textContent = 'Critical Error - Check Console';
                diagHealth.innerHTML = `<span style="color: ${COLORS.red}">Error: ${error.message}</span>`;
            }
        }
        
        // ===== DYNAMIC UPDATES =====
        function startDynamicUpdates() {
            setInterval(() => {
                currentDataIndex = (currentDataIndex + 1) % MISSION_DATA.length;
                
                // Update all dynamic charts
                updateDepthChart();
                updateEngineChart();
                updateHullChart();
                updateNavChart();
                updateSonarDisplay();
                updateResourceChart();
                updatePowerChart();
                
                // Update metrics and status
                updateMetrics();
                updateStatusBar();
            }, 500); // Update every 500ms for smooth animation
            
            // Update radar sweep more frequently
            setInterval(() => {
                updateRadarDisplay();
            }, 50);
        }
        
        // ===== DEPTH CHART =====
        function renderDepthChart() {
            return new Promise((resolve) => {
                const windowSize = 50;
                const data = MISSION_DATA.slice(0, windowSize);
                
                Plotly.newPlot('depth-chart', [{
                    x: data.map(d => d.time),
                    y: data.map(d => d.depth),
                    type: 'scatter',
                    mode: 'lines',
                    fill: 'tozeroy',
                    line: { 
                        color: COLORS.cyan, 
                        width: 2 
                    },
                    fillcolor: 'rgba(0, 229, 255, 0.1)'
                }], {
                    ...chartLayout,
                    yaxis: { 
                        ...chartLayout.yaxis, 
                        autorange: 'reversed',
                        title: 'Depth (m)'
                    },
                    xaxis: {
                        ...chartLayout.xaxis,
                        title: 'Time'
                    }
                }, chartConfig);
                resolve();
            });
        }
        
        function updateDepthChart() {
            const windowSize = 50;
            const start = Math.max(0, currentDataIndex - windowSize);
            const data = MISSION_DATA.slice(start, currentDataIndex + 1);
            
            Plotly.react('depth-chart', [{
                x: data.map(d => d.time),
                y: data.map(d => d.depth),
                type: 'scatter',
                mode: 'lines',
                fill: 'tozeroy',
                line: { color: COLORS.cyan, width: 2 },
                fillcolor: 'rgba(0, 229, 255, 0.1)'
            }], {
                ...chartLayout,
                yaxis: { 
                    ...chartLayout.yaxis, 
                    autorange: 'reversed',
                    title: 'Depth (m)'
                }
            }, chartConfig);
        }
        
        // ===== ENGINE CHART =====
        function renderEngineChart() {
            return new Promise((resolve) => {
                const windowSize = 50;
                const data = MISSION_DATA.slice(0, windowSize);
                
                Plotly.newPlot('engine-chart', [{
                    x: data.map(d => d.time),
                    y: data.map(d => d.engine_temp),
                    type: 'scatter',
                    mode: 'lines',
                    fill: 'tozeroy',
                    line: { 
                        color: COLORS.amber, 
                        width: 2 
                    },
                    fillcolor: 'rgba(255, 167, 38, 0.1)'
                }], {
                    ...chartLayout,
                    yaxis: {
                        ...chartLayout.yaxis,
                        title: 'Temp (°C)'
                    }
                }, chartConfig);
                resolve();
            });
        }
        
        function updateEngineChart() {
            const windowSize = 50;
            const start = Math.max(0, currentDataIndex - windowSize);
            const data = MISSION_DATA.slice(start, currentDataIndex + 1);
            
            Plotly.react('engine-chart', [{
                x: data.map(d => d.time),
                y: data.map(d => d.engine_temp),
                type: 'scatter',
                mode: 'lines',
                fill: 'tozeroy',
                line: { color: COLORS.amber, width: 2 },
                fillcolor: 'rgba(255, 167, 38, 0.1)'
            }], {
                ...chartLayout,
                yaxis: { ...chartLayout.yaxis, title: 'Temp (°C)' }
            }, chartConfig);
        }
        
        // ===== HULL STRESS CHART =====
        function renderHullChart() {
            return new Promise((resolve) => {
                const windowSize = 50;
                const data = MISSION_DATA.slice(0, windowSize);
                
                Plotly.newPlot('hull-chart', [{
                    x: data.map(d => d.time),
                    y: data.map(d => d.hull_stress),
                    type: 'scatter',
                    mode: 'lines',
                    fill: 'tozeroy',
                    line: { 
                        color: COLORS.red, 
                        width: 2 
                    },
                    fillcolor: 'rgba(255, 23, 68, 0.1)'
                }], {
                    ...chartLayout,
                    yaxis: {
                        ...chartLayout.yaxis,
                        title: 'Stress (MPa)'
                    }
                }, chartConfig);
                resolve();
            });
        }
        
        function updateHullChart() {
            const windowSize = 50;
            const start = Math.max(0, currentDataIndex - windowSize);
            const data = MISSION_DATA.slice(start, currentDataIndex + 1);
            
            Plotly.react('hull-chart', [{
                x: data.map(d => d.time),
                y: data.map(d => d.hull_stress),
                type: 'scatter',
                mode: 'lines',
                fill: 'tozeroy',
                line: { color: COLORS.red, width: 2 },
                fillcolor: 'rgba(255, 23, 68, 0.1)'
            }], {
                ...chartLayout,
                yaxis: { ...chartLayout.yaxis, title: 'Stress (MPa)' }
            }, chartConfig);
        }
        
        // ===== NAVIGATION CHART =====
        function renderNavChart() {
            return new Promise((resolve) => {
                const data = MISSION_DATA.slice(0, currentDataIndex + 1);
                
                Plotly.newPlot('nav-chart', [{
                    x: data.map(d => d.position_x),
                    y: data.map(d => d.position_y),
                    type: 'scatter',
                    mode: 'lines+markers',
                    line: { 
                        color: COLORS.cyan, 
                        width: 2 
                    },
                    marker: {
                        color: COLORS.cyan,
                        size: 3
                    }
                }], {
                    ...chartLayout,
                    xaxis: {
                        ...chartLayout.xaxis,
                        title: 'X Position (km)'
                    },
                    yaxis: {
                        ...chartLayout.yaxis,
                        title: 'Y Position (km)'
                    }
                }, chartConfig);
                resolve();
            });
        }
        
        function updateNavChart() {
            const data = MISSION_DATA.slice(0, currentDataIndex + 1);
            
            Plotly.react('nav-chart', [{
                x: data.map(d => d.position_x),
                y: data.map(d => d.position_y),
                type: 'scatter',
                mode: 'lines+markers',
                line: { color: COLORS.cyan, width: 2 },
                marker: { color: COLORS.cyan, size: 3 }
            }], {
                ...chartLayout,
                xaxis: { ...chartLayout.xaxis, title: 'X Position (km)' },
                yaxis: { ...chartLayout.yaxis, title: 'Y Position (km)' }
            }, chartConfig);
        }
        
        // ===== SONAR DISPLAY - DYNAMIC =====
        function renderSonarDisplay() {
            return new Promise((resolve) => {
                const windowSize = 100;
                const data = MISSION_DATA.slice(0, windowSize);
                
                Plotly.newPlot('sonar-display', [{
                    x: data.map(d => d.time),
                    y: data.map(d => d.sonar_signal),
                    type: 'scatter',
                    mode: 'lines',
                    line: { 
                        color: COLORS.green, 
                        width: 2,
                        shape: 'spline'
                    },
                    fill: 'tozeroy',
                    fillcolor: 'rgba(0, 255, 65, 0.1)'
                }], {
                    ...chartLayout,
                    yaxis: {
                        ...chartLayout.yaxis,
                        title: 'Signal Strength'
                    }
                }, chartConfig);
                resolve();
            });
        }
        
        function updateSonarDisplay() {
            const windowSize = 100;
            const start = Math.max(0, currentDataIndex - windowSize);
            const data = MISSION_DATA.slice(start, currentDataIndex + 1);
            
            Plotly.react('sonar-display', [{
                x: data.map(d => d.time),
                y: data.map(d => d.sonar_signal),
                type: 'scatter',
                mode: 'lines',
                line: { color: COLORS.green, width: 2, shape: 'spline' },
                fill: 'tozeroy',
                fillcolor: 'rgba(0, 255, 65, 0.1)'
            }], {
                ...chartLayout,
                yaxis: { ...chartLayout.yaxis, title: 'Signal Strength' }
            }, chartConfig);
        }
        
        // ===== RADAR DISPLAY - NAVY TACTICAL SWEEP =====
        function renderRadarDisplay() {
            return new Promise((resolve) => {
                const current = MISSION_DATA[currentDataIndex];
                const r = Math.sqrt(current.position_x**2 + current.position_y**2) % 100;
                const theta = (Math.atan2(current.position_y, current.position_x) * 180 / Math.PI + 360) % 360;

                const sweepData = [
                    // Concentric Continuous White Rings
                    { type: 'scatterpolar', r: [25, 25], theta: [0, 360], mode: 'lines', line: { color: 'rgba(255, 255, 255, 0.3)', width: 1 } },
                    { type: 'scatterpolar', r: [50, 50], theta: [0, 360], mode: 'lines', line: { color: 'rgba(255, 255, 255, 0.3)', width: 1 } },
                    { type: 'scatterpolar', r: [75, 75], theta: [0, 360], mode: 'lines', line: { color: 'rgba(255, 255, 255, 0.3)', width: 1 } },
                    { type: 'scatterpolar', r: [100, 100], theta: [0, 360], mode: 'lines', line: { color: 'rgba(255, 255, 255, 0.7)', width: 2 } },
                    
                    // Cinematic Scan Wedge (Blue Light Flare)
                    {
                        type: 'scatterpolar',
                        r: [0, 100, 100, 0],
                        theta: [radarAngle, radarAngle, radarAngle - 15, radarAngle],
                        fill: 'toself',
                        fillcolor: 'rgba(0, 217, 255, 0.3)',
                        line: { color: COLORS.cyan, width: 2 },
                        name: 'Scan Beam'
                    },
                    // Contacts
                    {
                        type: 'scatterpolar',
                        r: [r],
                        theta: [theta],
                        mode: 'markers',
                        marker: {
                            color: COLORS.cyan,
                            size: 14,
                            symbol: 'diamond',
                            line: { color: COLORS.text, width: 2 },
                            opacity: 0.9
                        },
                        name: 'Target'
                    }
                ];

                Plotly.newPlot('radar-display', sweepData, {
                    ...chartLayout,
                    polar: {
                        bgcolor: 'rgba(0,0,0,0)',
                        radialaxis: { 
                            visible: true, 
                            range: [0, 100], 
                            gridcolor: 'rgba(255, 255, 255, 0.15)', 
                            showticklabels: false 
                        },
                        angularaxis: { 
                            gridcolor: 'rgba(255, 255, 255, 0.15)', 
                            color: COLORS.text, 
                            rotation: 90, 
                            direction: 'clockwise' 
                        }
                    },
                    margin: { l: 20, r: 20, t: 20, b: 20 },
                    showlegend: false
                }, chartConfig);
                resolve();
            });
        }

        function updateRadarDisplay() {
            radarAngle = (radarAngle + 4) % 360;
            const current = MISSION_DATA[currentDataIndex];
            const r = Math.sqrt(current.position_x**2 + current.position_y**2) % 100;
            const theta = (Math.atan2(current.position_y, current.position_x) * 180 / Math.PI + 360) % 360;

            Plotly.react('radar-display', [
                // Keep White Rings
                { type: 'scatterpolar', r: [25, 25], theta: [0, 360], mode: 'lines', line: { color: 'rgba(255, 255, 255, 0.3)', width: 1 } },
                { type: 'scatterpolar', r: [50, 50], theta: [0, 360], mode: 'lines', line: { color: 'rgba(255, 255, 255, 0.3)', width: 1 } },
                { type: 'scatterpolar', r: [75, 75], theta: [0, 360], mode: 'lines', line: { color: 'rgba(255, 255, 255, 0.3)', width: 1 } },
                { type: 'scatterpolar', r: [100, 100], theta: [0, 360], mode: 'lines', line: { color: 'rgba(255, 255, 255, 0.7)', width: 2 } },
                
                // Update Blue Scan Beam
                {
                    type: 'scatterpolar',
                    r: [0, 100, 100, 0],
                    theta: [radarAngle, radarAngle, radarAngle - 20, radarAngle],
                    fill: 'toself',
                    fillcolor: 'rgba(0, 217, 255, 0.3)',
                    line: { color: COLORS.cyan, width: 2 },
                    name: 'Scan'
                },
                // Update Target
                {
                    type: 'scatterpolar',
                    r: [r],
                    theta: [theta],
                    mode: 'markers',
                    marker: {
                        color: COLORS.cyan,
                        size: 15,
                        symbol: 'diamond',
                        line: { color: COLORS.text, width: 2 },
                        opacity: 0.9
                    },
                    name: 'Target'
                }
            ], {
                ...chartLayout,
                polar: {
                    bgcolor: 'rgba(0,0,0,0)',
                    radialaxis: { 
                        visible: true, 
                        range: [0, 100], 
                        gridcolor: 'rgba(255, 255, 255, 0.15)', 
                        showticklabels: false 
                    },
                    angularaxis: { 
                        gridcolor: 'rgba(255, 255, 255, 0.15)', 
                        color: COLORS.text, 
                        rotation: 90, 
                        direction: 'clockwise' 
                    }
                },
                margin: { l: 20, r: 20, t: 20, b: 20 },
                showlegend: false
            }, chartConfig);
        }
        
        // ===== TERRAIN MAP - ENHANCED WITH MEANING & LEGENDS =====
        function renderTerrainMap() {
            return new Promise((resolve) => {
                const size = 60;
                const x = Array.from({length: size}, (_, i) => i * 0.5); // km
                const y = Array.from({length: size}, (_, i) => i * 0.5); // km
                const z = [];
                
                // Generate realistic seafloor terrain
                for (let i = 0; i < size; i++) {
                    const row = [];
                    for (let j = 0; j < size; j++) {
                        // Base depth
                        let depth = -200;
                        
                        // Underwater mountains/ridges
                        depth += Math.sin(i/5) * Math.cos(j/5) * 80;
                        
                        // Valleys and trenches
                        depth += Math.sin(i/8) * 60;
                        depth += Math.cos(j/7) * 50;
                        
                        // Detailed texture
                        depth += Math.sin(i/2) * Math.cos(j/2) * 15;
                        depth += Math.random() * 20 - 10;
                        
                        row.push(depth);
                    }
                    z.push(row);
                }
                
                Plotly.newPlot('terrain-map', [{
                    type: 'surface',
                    x: x,
                    y: y,
                    z: z,
                    colorscale: [
                        [0, '#000033'],      // Deep trench
                        [0.2, '#000066'],    // Deep ocean
                        [0.4, '#003399'],    // Medium depth
                        [0.6, '#0066cc'],    // Shallow
                        [0.8, COLORS.blue],  // Ridge
                        [1, COLORS.cyan]     // Peak
                    ],
                    showscale: true,
                    colorbar: {
                        title: 'Depth (m)',
                        titleside: 'right',
                        tickmode: 'linear',
                        tick0: -300,
                        dtick: 50,
                        len: 0.8,
                        thickness: 15,
                        bgcolor: 'rgba(0,0,0,0.3)',
                        bordercolor: COLORS.grid,
                        borderwidth: 1,
                        font: {
                            color: COLORS.text,
                            size: 10,
                            family: 'Inter, sans-serif'
                        }
                    },
                    contours: {
                        z: {
                            show: true,
                            usecolormap: true,
                            highlightcolor: COLORS.cyan,
                            project: {z: true},
                            width: 2
                        }
                    },
                    lighting: {
                        ambient: 0.5,
                        diffuse: 0.8,
                        specular: 0.3,
                        roughness: 0.5
                    }
                }], {
                    ...chartLayout,
                    scene: {
                        bgcolor: COLORS.bg,
                        xaxis: { 
                            gridcolor: COLORS.grid,
                            color: COLORS.text,
                            title: 'X Position (km)',
                            titlefont: { size: 10, family: 'Inter, sans-serif' }
                        },
                        yaxis: { 
                            gridcolor: COLORS.grid,
                            color: COLORS.text,
                            title: 'Y Position (km)',
                            titlefont: { size: 10, family: 'Inter, sans-serif' }
                        },
                        zaxis: { 
                            gridcolor: COLORS.grid,
                            color: COLORS.text,
                            title: 'Depth (m)',
                            titlefont: { size: 10, family: 'Inter, sans-serif' }
                        },
                        camera: {
                            eye: { x: 1.5, y: 1.5, z: 1.2 }
                        }
                    },
                    margin: { l: 0, r: 0, t: 20, b: 0 }
                }, chartConfig);
                resolve();
            });
        }
        
        // ===== POWER CHART - TRANSLUCENT NAVY DONUT =====
        function renderPowerChart() {
            return new Promise((resolve) => {
                const current = MISSION_DATA[currentDataIndex];
                
                Plotly.newPlot('power-chart', [{
                    values: [current.fuel, current.oxygen, current.battery],
                    labels: ['Fuel', 'Oxygen', 'Battery'],
                    type: 'pie',
                    hole: 0.6,
                    marker: {
                        colors: [
                            'rgba(0, 217, 255, 0.7)', 
                            'rgba(0, 123, 255, 0.7)', 
                            'rgba(0, 26, 53, 0.9)'
                        ],
                        line: { color: COLORS.bg, width: 2 }
                    },
                    textinfo: 'label+percent',
                    textfont: {
                        color: COLORS.text,
                        size: 9,
                        family: 'JetBrains Mono'
                    },
                    textposition: 'inside'
                }], {
                    ...chartLayout,
                    showlegend: false,
                    margin: { l: 10, r: 10, t: 10, b: 10 },
                    annotations: [{
                        font: { size: 10, color: COLORS.cyan, family: 'JetBrains Mono' },
                        showarrow: false, text: 'SYS', x: 0.5, y: 0.5
                    }]
                }, chartConfig);
                resolve();
            });
        }
        
        function updatePowerChart() {
            const current = MISSION_DATA[currentDataIndex];
            Plotly.restyle('power-chart', {
                values: [[current.fuel, current.oxygen, current.battery]]
            });
        }
        
        // ===== RESOURCE CHART - DYNAMIC =====
        function renderResourceChart() {
            return new Promise((resolve) => {
                const windowSize = 50;
                const data = MISSION_DATA.slice(0, windowSize);
                
                Plotly.newPlot('resource-chart', [
                    {
                        x: data.map(d => d.time),
                        y: data.map(d => d.fuel),
                        name: 'Fuel',
                        type: 'scatter',
                        mode: 'lines',
                        line: { color: COLORS.amber, width: 2 }
                    },
                    {
                        x: data.map(d => d.time),
                        y: data.map(d => d.oxygen),
                        name: 'Oxygen',
                        type: 'scatter',
                        mode: 'lines',
                        line: { color: COLORS.green, width: 2 }
                    },
                    {
                        x: data.map(d => d.time),
                        y: data.map(d => d.battery),
                        name: 'Battery',
                        type: 'scatter',
                        mode: 'lines',
                        line: { color: COLORS.blue, width: 2 }
                    }
                ], {
                    ...chartLayout,
                    showlegend: true,
                    legend: {
                        x: 0.65,
                        y: 1,
                        font: { size: 10, color: COLORS.text, family: 'Inter, sans-serif' },
                        bgcolor: 'rgba(0,0,0,0.3)',
                        bordercolor: COLORS.grid,
                        borderwidth: 1
                    },
                    yaxis: {
                        ...chartLayout.yaxis,
                        range: [0, 100],
                        title: 'Level (%)'
                    }
                }, chartConfig);
                resolve();
            });
        }
        
        function updateResourceChart() {
            const windowSize = 50;
            const start = Math.max(0, currentDataIndex - windowSize);
            const data = MISSION_DATA.slice(start, currentDataIndex + 1);
            
            Plotly.react('resource-chart', [
                {
                    x: data.map(d => d.time),
                    y: data.map(d => d.fuel),
                    name: 'Fuel',
                    type: 'scatter',
                    mode: 'lines',
                    line: { color: COLORS.amber, width: 2 }
                },
                {
                    x: data.map(d => d.time),
                    y: data.map(d => d.oxygen),
                    name: 'Oxygen',
                    type: 'scatter',
                    mode: 'lines',
                    line: { color: COLORS.green, width: 2 }
                },
                {
                    x: data.map(d => d.time),
                    y: data.map(d => d.battery),
                    name: 'Battery',
                    type: 'scatter',
                    mode: 'lines',
                    line: { color: COLORS.blue, width: 2 }
                }
            ], {
                ...chartLayout,
                showlegend: true,
                legend: {
                    x: 0.65,
                    y: 1,
                    font: { size: 10, color: COLORS.text, family: 'Inter, sans-serif' },
                    bgcolor: 'rgba(0,0,0,0.3)',
                    bordercolor: COLORS.grid,
                    borderwidth: 1
                },
                yaxis: {
                    ...chartLayout.yaxis,
                    range: [0, 100],
                    title: 'Level (%)'
                }
            }, chartConfig);
        }
        
        // ===== 3D SUBMARINE MODEL - ULTRA REALISTIC & LARGER =====
        function init3DSubmarine() {
            const container = document.getElementById('submarine-3d-viewer');
            const width = container.clientWidth;
            const height = container.clientHeight;
            
            // Scene setup
            const scene = new THREE.Scene();
            scene.fog = new THREE.FogExp2(0x0a0e14, 0.001);
            
            // Camera - Moved Closer for Larger Scale
            const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 1000);
            camera.position.set(12, 8, 16);
            camera.lookAt(0, 0, 0);
            
            // Renderer
            const renderer = new THREE.WebGLRenderer({ 
                antialias: true, 
                alpha: true 
            });
            renderer.setSize(width, height);
            renderer.setClearColor(0x0a0e14, 0.3);
            renderer.shadowMap.enabled = true;
            renderer.shadowMap.type = THREE.PCFSoftShadowMap;
            container.appendChild(renderer.domElement);
            
            // Lighting - Cinematic Ocean Depth
            const ambientLight = new THREE.AmbientLight(0x00d9ff, 0.2);
            scene.add(ambientLight);
            
            const surfaceLight = new THREE.DirectionalLight(0xffffff, 1.0);
            surfaceLight.position.set(10, 20, 10);
            surfaceLight.castShadow = true;
            scene.add(surfaceLight);
            
            const deepSpot = new THREE.SpotLight(0x00d9ff, 2, 100);
            deepSpot.position.set(0, 30, 0);
            deepSpot.angle = Math.PI / 4;
            deepSpot.penumbra = 0.3;
            scene.add(deepSpot);
            
            // Submarine group
            const submarineGroup = new THREE.Group();
            
            // Main hull - Hyper-Realistic Solid Mesh
            const hullGeometry = new THREE.CylinderGeometry(1.5, 1.5, 18, 48);
            const hullMaterial = new THREE.MeshStandardMaterial({
                color: 0x2c3e50,
                metalness: 0.8,
                roughness: 0.4,
                emissive: 0x00d9ff,
                emissiveIntensity: 0.05
            });
            const hull = new THREE.Mesh(hullGeometry, hullMaterial);
            hull.rotation.z = Math.PI / 2;
            hull.castShadow = true;
            hull.receiveShadow = true;
            submarineGroup.add(hull);
            
            // Wireframe overlay - More prominent
            const wireframeGeometry = new THREE.EdgesGeometry(hullGeometry);
            const wireframeMaterial = new THREE.LineBasicMaterial({
                color: 0x00d9ff,
                transparent: true,
                opacity: 1.0,
                linewidth: 2
            });
            const wireframe = new THREE.LineSegments(wireframeGeometry, wireframeMaterial);
            wireframe.rotation.z = Math.PI / 2;
            submarineGroup.add(wireframe);
            
            // Conning tower - Solid Technical Build
            const towerGeometry = new THREE.BoxGeometry(3, 3, 2);
            const towerMaterial = new THREE.MeshStandardMaterial({
                color: 0x1a252f,
                metalness: 0.8,
                roughness: 0.5,
                emissive: 0x00d9ff,
                emissiveIntensity: 0.1
            });
            const tower = new THREE.Mesh(towerGeometry, towerMaterial);
            tower.position.y = 2.3;
            tower.castShadow = true;
            submarineGroup.add(tower);
            
            // Periscope
            const periscopeGeometry = new THREE.CylinderGeometry(0.15, 0.15, 3, 16);
            const periscopeMaterial = new THREE.MeshPhongMaterial({
                color: 0x00e5ff,
                emissive: 0x00e5ff,
                emissiveIntensity: 0.5,
                shininess: 200
            });
            const periscope = new THREE.Mesh(periscopeGeometry, periscopeMaterial);
            periscope.position.set(0.5, 4.8, 0);
            submarineGroup.add(periscope);
            
            // Propeller - Real Brass Material
            const propGeometry = new THREE.TorusGeometry(1.3, 0.2, 16, 12);
            const propMaterial = new THREE.MeshStandardMaterial({
                color: 0xb8860b, // Brass
                metalness: 0.9,
                roughness: 0.2,
                emissive: 0xb8860b,
                emissiveIntensity: 0.2
            });
            const propeller = new THREE.Mesh(propGeometry, propMaterial);
            propeller.position.x = -9.5;
            propeller.rotation.y = Math.PI / 2;
            submarineGroup.add(propeller);
            
            // Propeller blades
            const bladeGeometry = new THREE.BoxGeometry(0.3, 2.5, 0.1);
            for (let i = 0; i < 4; i++) {
                const blade = new THREE.Mesh(bladeGeometry, propMaterial);
                blade.position.x = -9.5;
                blade.rotation.x = (i * Math.PI) / 2;
                submarineGroup.add(blade);
            }
            
            // Nose cone - Solid Aero Shell
            const noseGeometry = new THREE.SphereGeometry(1.5, 32, 32, 0, Math.PI);
            const noseMaterial = new THREE.MeshStandardMaterial({
                color: 0x2c3e50,
                metalness: 0.8,
                roughness: 0.4
            });
            const nose = new THREE.Mesh(noseGeometry, noseMaterial);
            nose.position.x = 9;
            nose.rotation.z = -Math.PI / 2;
            nose.castShadow = true;
            submarineGroup.add(nose);
            
            // Tail fin - Solid PBR Navy
            const tailGeometry = new THREE.ConeGeometry(1.5, 2, 4);
            const tailMaterial = new THREE.MeshStandardMaterial({
                color: 0x1a252f,
                metalness: 0.8,
                roughness: 0.5,
                emissive: 0x00d9ff,
                emissiveIntensity: 0.05
            });
            const tail = new THREE.Mesh(tailGeometry, tailMaterial);
            tail.position.x = -10;
            tail.rotation.z = Math.PI / 2;
            submarineGroup.add(tail);
            
            // Dorsal fins - Solid Steel
            const finGeometry = new THREE.BoxGeometry(0.4, 3.5, 1.2);
            const finMaterial = new THREE.MeshStandardMaterial({
                color: 0x2c3e50,
                metalness: 0.8,
                roughness: 0.4
            });
            
            const fin1 = new THREE.Mesh(finGeometry, finMaterial);
            fin1.position.set(-5, 0, 2);
            fin1.castShadow = true;
            submarineGroup.add(fin1);
            
            const fin2 = new THREE.Mesh(finGeometry, finMaterial);
            fin2.position.set(-5, 0, -2);
            fin2.castShadow = true;
            submarineGroup.add(fin2);
            
            // Tail Control Planes (Rudders) - [NEW GEOMETRY]
            const rudderGeometry = new THREE.BoxGeometry(0.2, 4.5, 1.5);
            const vRudder = new THREE.Mesh(rudderGeometry, finMaterial);
            vRudder.position.set(-9, 0, 0);
            submarineGroup.add(vRudder);
            
            const hRudder = new THREE.Mesh(rudderGeometry, finMaterial);
            hRudder.position.set(-9, 0, 0);
            hRudder.rotation.x = Math.PI / 2;
            submarineGroup.add(hRudder);
            
            // Navigation lights
            const navLightGeometry = new THREE.SphereGeometry(0.15, 12, 12);
            const redLightMaterial = new THREE.MeshBasicMaterial({
                color: 0xff0000,
                emissive: 0xff0000,
                emissiveIntensity: 1
            });
            const greenLightMaterial = new THREE.MeshBasicMaterial({
                color: 0x00ff00,
                emissive: 0x00ff00,
                emissiveIntensity: 1
            });
            
            const redLight = new THREE.Mesh(navLightGeometry, redLightMaterial);
            redLight.position.set(8, 0, -1.5);
            submarineGroup.add(redLight);
            
            const greenLight = new THREE.Mesh(navLightGeometry, greenLightMaterial);
            greenLight.position.set(8, 0, 1.5);
            submarineGroup.add(greenLight);
            
            // Add glow to lights
            const redGlow = new THREE.PointLight(0xff0000, 1, 5);
            redGlow.position.copy(redLight.position);
            submarineGroup.add(redGlow);
            
            const greenGlow = new THREE.PointLight(0x00ff00, 1, 5);
            greenGlow.position.copy(greenLight.position);
            submarineGroup.add(greenGlow);
            
            scene.add(submarineGroup);
            
            // Underwater particles - Increased Density (Marine Snow)
            const particlesGeometry = new THREE.BufferGeometry();
            const particlesCount = 1500;
            const positions = new Float32Array(particlesCount * 3);
            
            for (let i = 0; i < particlesCount * 3; i++) {
                positions[i] = (Math.random() - 0.5) * 120;
            }
            
            particlesGeometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));
            const particlesMaterial = new THREE.PointsMaterial({
                color: 0x00d9ff,
                size: 0.15,
                transparent: true,
                opacity: 0.4,
                blending: THREE.AdditiveBlending
            });
            const particles = new THREE.Points(particlesGeometry, particlesMaterial);
            scene.add(particles);
            
            // Animation loop
            function animate() {
                requestAnimationFrame(animate);
                
                // Rotate submarine
                submarineGroup.rotation.y += 0.004;
                const yaw = (submarineGroup.rotation.y * 180 / Math.PI % 360).toFixed(1);
                
                const pitchVal = Math.sin(Date.now() * 0.0002) * 0.1;
                const rollVal = Math.cos(Date.now() * 0.0003) * 0.05;
                
                submarineGroup.rotation.x = pitchVal;
                submarineGroup.rotation.z = rollVal;
                
                const pitch = (pitchVal * 180 / Math.PI).toFixed(2);
                const roll = (rollVal * 180 / Math.PI).toFixed(2);
                
                // Update Overlay Values
                document.getElementById('vessel-yaw').textContent = `${yaw}°`;
                document.getElementById('vessel-pitch').textContent = `${pitch}°`;
                document.getElementById('vessel-roll').textContent = `${roll}°`;
                
                // Spin propeller
                propeller.rotation.z += 0.2;
                submarineGroup.children.forEach(child => {
                    if (child.geometry && child.geometry.type === 'BoxGeometry' && 
                        child.position.x < -9) {
                        child.rotation.x += 0.2;
                    }
                });
                
                // Drift particles
                const positions = particles.geometry.attributes.position.array;
                for (let i = 0; i < positions.length; i += 3) {
                    positions[i + 1] += 0.015;
                    if (positions[i + 1] > 50) positions[i + 1] = -50;
                }
                particles.geometry.attributes.position.needsUpdate = true;
                particles.rotation.y += 0.0005;
                
                // Pulse navigation lights
                const pulseIntensity = (Math.sin(Date.now() * 0.005) + 1) / 2;
                redGlow.intensity = 0.5 + pulseIntensity * 0.5;
                greenGlow.intensity = 0.5 + pulseIntensity * 0.5;
                
                renderer.render(scene, camera);
            }
            
            animate();
            
            // Handle window resize
            window.addEventListener('resize', () => {
                const newWidth = container.clientWidth;
                const newHeight = container.clientHeight;
                camera.aspect = newWidth / newHeight;
                camera.updateProjectionMatrix();
                renderer.setSize(newWidth, newHeight);
            });
        }
        
        // ===== UPDATE METRICS =====
        function updateMetrics() {
            const current = MISSION_DATA[currentDataIndex];
            const container = document.getElementById('metrics-display');
            
            const metrics = [
                { 
                    label: 'Speed', 
                    value: current.speed.toFixed(1), 
                    unit: 'KTS',
                    status: 'normal'
                },
                { 
                    label: 'Depth', 
                    value: current.depth.toFixed(1), 
                    unit: 'M',
                    status: 'info'
                },
                { 
                    label: 'Engine Temp', 
                    value: current.engine_temp.toFixed(1), 
                    unit: '°C',
                    status: current.engine_temp > 90 ? 'warning' : 'normal'
                },
                { 
                    label: 'Hull Stress', 
                    value: current.hull_stress.toFixed(0), 
                    unit: 'MPa',
                    status: current.hull_stress > 150 ? 'critical' : 'normal'
                },
                { 
                    label: 'Fuel Level', 
                    value: current.fuel.toFixed(0), 
                    unit: '%',
                    status: current.fuel < 20 ? 'warning' : 'normal'
                },
                { 
                    label: 'Oxygen', 
                    value: current.oxygen.toFixed(0), 
                    unit: '%',
                    status: current.oxygen < 20 ? 'critical' : 'normal'
                },
                { 
                    label: 'Battery', 
                    value: current.battery.toFixed(0), 
                    unit: '%',
                    status: current.battery < 20 ? 'warning' : 'normal'
                },
                { 
                    label: 'Position X', 
                    value: current.position_x.toFixed(1), 
                    unit: 'KM',
                    status: 'info'
                },
                { 
                    label: 'Position Y', 
                    value: current.position_y.toFixed(1), 
                    unit: 'KM',
                    status: 'info'
                },
                { 
                    label: 'Sonar Signal', 
                    value: current.sonar_signal.toFixed(2), 
                    unit: 'dB',
                    status: 'normal'
                }
            ];
            
            container.innerHTML = metrics.map(m => `
                <div class="metric-card">
                    <div class="metric-label">${m.label}</div>
                    <div class="metric-value metric-${m.status}">
                        ${m.value}<span class="metric-unit">${m.unit}</span>
                    </div>
                </div>
            `).join('');
        }
        
        // ===== UPDATE STATUS BAR =====
        function updateStatusBar() {
            const current = MISSION_DATA[currentDataIndex];
            
            document.getElementById('current-depth').textContent = 
                `${current.depth.toFixed(1)} M`;
            
            document.getElementById('current-speed').textContent = 
                `${current.speed.toFixed(1)} KTS`;
            
            // Hull integrity calculation
            const maxStress = 200;
            const integrity = Math.max(0, 100 - (current.hull_stress / maxStress * 100));
            const hullElement = document.getElementById('hull-integrity');
            hullElement.textContent = `${integrity.toFixed(0)}%`;
            
            if (integrity < 50) {
                hullElement.classList.add('alert');
            } else {
                hullElement.classList.remove('alert');
            }
        }
        
        // ===== MISSION TIMER =====
        function startMissionTimer() {
            let seconds = 0;
            setInterval(() => {
                seconds++;
                const h = Math.floor(seconds / 3600).toString().padStart(2, '0');
                const m = Math.floor((seconds % 3600) / 60).toString().padStart(2, '0');
                const s = (seconds % 60).toString().padStart(2, '0');
                document.getElementById('mission-timer').textContent = `${h}:${m}:${s}`;
            }, 1000);
        }
        
        // ===== START APPLICATION =====
        window.addEventListener('load', () => {
            setTimeout(initializeTacticalSystems, 500);
        });
    </script>
</body>
</html>'''
    
    # Write HTML file
    output_path = 'outputs/submarine_tactical_hud_final.html'
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ Ultra-Enhanced Tactical HUD with Optimized Fonts generated!")
    print(f"📁 Location: {output_path}")
    print(f"🌐 Opening in default browser...")
    
    # Open in browser
    abs_path = os.path.abspath(output_path)
    webbrowser.open(f'file://{abs_path}')
    
    return output_path


def main():
    """Main execution function"""
    print("\n" + "="*70)
    print("🚢 SUBMARINE TACTICAL COMMAND SYSTEM - FINAL VERSION")
    print("="*70)
    print("Version: 4.0 Final - Optimized Typography")
    print("Features:")
    print("  ✓ Real-time Dynamic Updates")
    print("  ✓ Realistic 3D Submarine Model (Larger & Detailed)")
    print("  ✓ Animated Radar Sweep with Rotating Scan Line")
    print("  ✓ Meaningful Seafloor Terrain with Depth Legends")
    print("  ✓ Fixed Power Distribution Pie Chart")
    print("  ✓ All Graphs Update Dynamically")
    print("  ✓ PROFESSIONAL TYPOGRAPHY (Inter, Saira, JetBrains Mono)")
    print("="*70 + "\n")
    
    # Run simulation
    mission_data = run_simulation()
    
    # Generate dashboard
    dashboard_path = generate_enhanced_dashboard(mission_data)
    
    print("\n" + "="*70)
    print("⚓ ALL TACTICAL SYSTEMS ONLINE")
    print("="*70)
    print(f"✓ Simulation: outputs/submarine_mission_data.csv")
    print(f"✓ Dashboard: {dashboard_path}")
    print(f"✓ Data Points: {len(mission_data)}")
    print(f"✓ Real-Time Updates: ACTIVE")
    print(f"✓ 3D Submarine: Enhanced & Realistic")
    print(f"✓ Radar Sweep: Animated Scanning")
    print(f"✓ Terrain Map: Depth Legends Enabled")
    print(f"✓ Typography: Optimized & Professional")
    print("="*70)
    print("\n🎯 Final enhanced system ready. Good hunting, Captain! ⚓\n")


if __name__ == "__main__":
    main()