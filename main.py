"""
MAIN.PY - SUBMARINE DIGITAL TWIN COMPLETE PIPELINE
Executes the entire project workflow from data generation to reporting
"""

import os
import sys
import argparse

def print_header(title):
    """Print formatted section header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70 + "\n")

def run_complete_pipeline(skip_training=False, quick_mode=False):
    """
    Run the complete submarine digital twin pipeline
    
    Args:
        skip_training: Skip AI model training if models already exist
        quick_mode: Use reduced dataset size for faster execution
    """
    
    print("\n" + "╔" + "="*68 + "╗")
    print("║" + " "*15 + "🚢 SUBMARINE DIGITAL TWIN" + " "*29 + "║")
    print("║" + " "*10 + "Complete AI & ML Pipeline Execution" + " "*23 + "║")
    print("╚" + "="*68 + "╝\n")
    
    # Step 1: Data Generation
    print_header("STEP 1: DATA GENERATION")
    
    data_file = 'data/submarine_training_data.csv'
    
    if os.path.exists(data_file) and skip_training:
        print(f"✅ Using existing dataset: {data_file}")
    else:
        print("📊 Generating submarine operational data...")
        
        from src.data_generator import MissionDataGenerator
        
        generator = MissionDataGenerator()
        n_missions = 10 if quick_mode else 25
        
        print(f"   Generating {n_missions} missions...")
        dataset = generator.generate_dataset(n_missions=n_missions)
        generator.save_dataset(dataset)
        
        print(f"\n✅ Data generation complete: {len(dataset):,} samples")
    
    # Step 2: LSTM Training
    print_header("STEP 2: LSTM MODEL TRAINING")
    
    lstm_model_file = 'models/lstm_model.h5'
    
    if os.path.exists(lstm_model_file) and skip_training:
        print(f"✅ Using existing LSTM model: {lstm_model_file}")
    else:
        print("🧠 Training LSTM predictor for hull stress forecasting...")
        
        from src.lstm_trainer import main as train_lstm
        
        lstm_model = train_lstm()
        
        print("\n✅ LSTM training complete")
    
    # Step 3: Random Forest Training
    print_header("STEP 3: RANDOM FOREST CLASSIFIER TRAINING")
    
    rf_model_file = 'models/rf_classifier.pkl'
    
    if os.path.exists(rf_model_file) and skip_training:
        print(f"✅ Using existing Random Forest model: {rf_model_file}")
    else:
        print("🌲 Training Random Forest for emergency classification...")
        
        from src.random_forest_trainer import main as train_rf
        
        rf_model = train_rf()
        
        print("\n✅ Random Forest training complete")
    
    # Step 4: Simulation
    print_header("STEP 4: MISSION SIMULATION")
    
    print("🚀 Running intelligent submarine mission simulation...")
    
    from src.realtime_simulation import run_ai_simulation, save_simulation_results
    
    duration = 150 if quick_mode else 200
    df_history, alerts = run_ai_simulation(duration=duration)
    save_simulation_results(df_history, alerts)
    
    print("\n✅ Simulation complete")
    
    # Step 5: 3D Visualization
    print_header("STEP 5: 3D VISUALIZATION")
    
    print("🎨 Creating 3D submarine visualization...")
    
    from src.visualization_3d import save_3d_visualization
    
    final_state = df_history.iloc[-1].to_dict()
    save_3d_visualization(final_state)
    
    print("\n✅ 3D visualization complete")
    
    # Step 6: Dashboard
    print_header("STEP 6: INTERACTIVE DASHBOARD")
    
    print("📊 Creating monitoring dashboard...")
    
    from src.dashboard import save_dashboard
    
    save_dashboard(df_history)
    
    print("\n✅ Dashboard complete")
    
    # Step 7: Mission Report
    print_header("STEP 7: MISSION REPORT GENERATION")
    
    print("📝 Generating comprehensive mission report...")
    
    from src.mission_report import save_mission_report
    
    report = save_mission_report(df_history, alerts)
    
    print("\n✅ Report generation complete")
    
    # Final Summary
    print_header("🎉 PIPELINE EXECUTION COMPLETE")
    
    print("📁 Generated Files:")
    print("   ✓ Training Dataset:     data/submarine_training_data.csv")
    print("   ✓ LSTM Model:           models/lstm_model.h5")
    print("   ✓ Random Forest:        models/rf_classifier.pkl")
    print("   ✓ Simulation Results:   outputs/simulation_results.csv")
    print("   ✓ 3D Visualization:     outputs/submarine_3d.html")
    print("   ✓ Dashboard:            outputs/dashboard.html")
    print("   ✓ Mission Report:       outputs/mission_report.txt")
    
    print("\n📊 Quick Stats:")
    print(f"   • Simulation Duration:  {df_history['time'].max():.0f} seconds")
    print(f"   • Max Depth Reached:    {df_history['depth'].max():.1f} m")
    print(f"   • Total Alerts:         {len(alerts)}")
    print(f"   • Final Safety Score:   {df_history.iloc[-1]['hull_stress']:.1f} MPa")
    
    print("\n💡 Next Steps:")
    print("   1. Open outputs/dashboard.html in your browser")
    print("   2. View outputs/submarine_3d.html for 3D visualization")
    print("   3. Read outputs/mission_report.txt for detailed analysis")
    
    print("\n" + "="*70)
    print("✅ All systems operational. Project complete!")
    print("="*70 + "\n")

def main():
    """Main function with command line arguments"""
    
    parser = argparse.ArgumentParser(
        description='Submarine Digital Twin - Complete AI Pipeline',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                    # Run complete pipeline
  python main.py --quick            # Quick mode (smaller dataset)
  python main.py --skip-training    # Use existing models
        """
    )
    
    parser.add_argument('--skip-training', action='store_true',
                       help='Skip model training if models already exist')
    parser.add_argument('--quick', action='store_true',
                       help='Quick mode with reduced dataset size')
    
    args = parser.parse_args()
    
    try:
        run_complete_pipeline(
            skip_training=args.skip_training,
            quick_mode=args.quick
        )
    except KeyboardInterrupt:
        print("\n\n⚠️  Pipeline interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
