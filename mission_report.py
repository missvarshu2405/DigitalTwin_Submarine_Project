"""
FILE 8: MISSION REPORT
Automated comprehensive mission report generation
"""

import numpy as np
import pandas as pd
import os
import sys
from datetime import datetime

def generate_mission_report(df_history, alerts_log=None):
    """
    Generate comprehensive mission report
    
    Args:
        df_history: DataFrame with simulation history
        alerts_log: List of alerts from the mission
    
    Returns:
        String containing the formatted report
    """
    
    # Calculate statistics
    duration = df_history['time'].max()
    max_depth = df_history['depth'].max()
    avg_depth = df_history['depth'].mean()
    max_speed = df_history['speed'].max()
    avg_speed = df_history['speed'].mean()
    max_stress = df_history['hull_stress'].max()
    max_temp = df_history['engine_temp'].max()
    
    # Final state
    final_state = df_history.iloc[-1]
    
    # Distance traveled
    distance = np.sqrt(final_state['position_x']**2 + final_state['position_y']**2)
    
    # Safety analysis
    try:
        from src.submarine_physics import SubmarinePhysics
    except ImportError:
        try:
            from submarine_physics import SubmarinePhysics
        except ImportError:
            sys.path.append(os.path.dirname(os.path.abspath(__file__)))
            from submarine_physics import SubmarinePhysics
            
    sub_temp = SubmarinePhysics()
    sub_temp.state = final_state.to_dict()
    final_safety = sub_temp.get_safety_score()
    
    # Count critical events
    n_alerts = len(alerts_log) if alerts_log else 0
    critical_alerts = [a for a in alerts_log if 'CRITICAL' in a] if alerts_log else []
    
    # Resource consumption
    fuel_consumed = 100 - final_state['fuel']
    oxygen_consumed = 100 - final_state['oxygen']
    battery_used = 100 - final_state['battery']
    
    # Generate report
    report = f"""
╔══════════════════════════════════════════════════════════════════════╗
║                 🚢 SUBMARINE DIGITAL TWIN                             ║
║                    MISSION ANALYSIS REPORT                           ║
╚══════════════════════════════════════════════════════════════════════╝

REPORT GENERATED: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 MISSION SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Duration:                {duration:.0f} seconds ({duration/60:.1f} minutes)
Distance Traveled:       {distance:.1f} meters
Samples Recorded:        {len(df_history):,} timesteps

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 OPERATIONAL PARAMETERS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DEPTH:
  Maximum:               {max_depth:.1f} m
  Average:               {avg_depth:.1f} m
  Final:                 {final_state['depth']:.1f} m

SPEED:
  Maximum:               {max_speed:.1f} knots
  Average:               {avg_speed:.1f} knots
  Final:                 {final_state['speed']:.1f} knots

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️  SAFETY METRICS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

HULL INTEGRITY:
  Maximum Stress:        {max_stress:.1f} MPa (Limit: 400 MPa)
  Status:                {'⚠️ EXCEEDED LIMITS' if max_stress > 400 else '✅ WITHIN LIMITS'}
  Final Integrity:       {final_state['hull_integrity']:.1f}%

ENGINE SYSTEMS:
  Maximum Temp:          {max_temp:.1f} °C (Limit: 150 °C)
  Status:                {'⚠️ OVERHEATED' if max_temp > 150 else '✅ NORMAL'}
  Final Temp:            {final_state['engine_temp']:.1f} °C

ALERTS:
  Total Alerts:          {n_alerts}
  Critical Incidents:    {len(critical_alerts)}
  Status:                {'🚨 CRITICAL EVENTS OCCURRED' if critical_alerts else '✅ NO CRITICAL EVENTS'}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔋 RESOURCE CONSUMPTION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Fuel:
  Consumed:              {fuel_consumed:.1f}%
  Remaining:             {final_state['fuel']:.1f}%

Oxygen:
  Consumed:              {oxygen_consumed:.1f}%
  Remaining:             {final_state['oxygen']:.1f}%

Battery:
  Used:                  {battery_used:.1f}%
  Remaining:             {final_state['battery']:.1f}%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎯 MISSION STATUS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Final Safety Score:      {final_safety:.1f}%

Overall Status:          """
    
    # Determine status
    if final_safety > 80 and not critical_alerts:
        report += "✅ MISSION SUCCESS - All systems nominal\n"
    elif final_safety > 50:
        report += "⚠️  MISSION COMPLETE - Minor issues detected\n"
    else:
        report += "🚨 MISSION CRITICAL - Immediate maintenance required\n"
    
    report += "\n"
    
    # Add critical alerts if any
    if critical_alerts:
        report += f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🚨 CRITICAL ALERTS SUMMARY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"""
        for i, alert in enumerate(critical_alerts[:10], 1):  # Show first 10
            report += f"{i}. {alert}\n"
        
        if len(critical_alerts) > 10:
            report += f"\n... and {len(critical_alerts) - 10} more critical alerts\n"
    
    report += """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📝 RECOMMENDATIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

"""
    
    # Generate recommendations
    recommendations = []
    
    if max_stress > 350:
        recommendations.append("⚠️  Hull experienced extreme stress - Full structural inspection required")
    if max_temp > 130:
        recommendations.append("⚠️  Engine overheating detected - Cooling system check recommended")
    if final_state['fuel'] < 30:
        recommendations.append("⛽ Fuel reserves low - Refuel before next mission")
    if final_state['oxygen'] < 50:
        recommendations.append("💨 Oxygen levels depleted - Life support system maintenance needed")
    if final_state['hull_integrity'] < 90:
        recommendations.append("🔧 Hull integrity degraded - Repair work required")
    
    if not recommendations:
        recommendations.append("✅ All systems performed within acceptable parameters")
        recommendations.append("✅ Submarine ready for next mission")
    
    for i, rec in enumerate(recommendations, 1):
        report += f"{i}. {rec}\n"
    
    report += """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
END OF REPORT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    
    return report

def save_mission_report(df_history, alerts_log=None, filepath='outputs/mission_report.txt'):
    """Save mission report to file"""
    report = generate_mission_report(df_history, alerts_log)
    
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"💾 Mission report saved: {filepath}")
    
    return report

def main():
    """Generate mission report from simulation results"""
    print("="*70)
    print("📝 MISSION REPORT GENERATOR")
    print("="*70)
    
    # Load simulation results
    # User Input
    default_path = 'outputs/simulation_results.csv'
    
    print(f"\nInput simulation file [default: {default_path}]:")
    user_path = input("> ").strip()
    
    results_path = user_path if user_path else default_path
    alerts_path = results_path.replace('.csv', '_alerts.txt')
    
    if not os.path.exists(results_path):
        print(f"\n❌ Error: File not found: {results_path}")
        print("   Please run 06_realtime_simulation.py first.")
        return
    
    print(f"\n📂 Loading simulation data...")
    df_history = pd.read_csv(results_path)
    print(f"✅ Loaded {len(df_history)} timesteps")
    
    # Load alerts if available
    alerts_log = []
    if os.path.exists(alerts_path):
        with open(alerts_path, 'r') as f:
            alerts_log = f.read().splitlines()
        print(f"✅ Loaded {len(alerts_log)} alerts")
    
    # Generate report
    print(f"\n📝 Generating mission report...")
    report = generate_mission_report(df_history, alerts_log)
    
    # Display report
    print("\n" + report)
    
    # Save report
    save_mission_report(df_history, alerts_log)
    
    print("\n✅ MISSION REPORT GENERATION COMPLETE!")

if __name__ == "__main__":
    main()
