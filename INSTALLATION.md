# Installation & Usage Guide

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download this project
cd submarine_digital_twin

# Install required packages
pip install -r requirements.txt
```

### 2. Run Complete Pipeline

```bash
# Run everything at once
python main.py

# Quick mode (faster, smaller dataset)
python main.py --quick

# Use existing models (skip training)
python main.py --skip-training
```

## 📋 Step-by-Step Execution

If you prefer to run each component individually:

### Step 1: Generate Training Data
```bash
python src/02_data_generator.py
```
This creates `data/submarine_training_data.csv` with ~10,000 operational samples.

### Step 2: Train LSTM Model
```bash
python src/03_lstm_trainer.py
```
Trains the hull stress prediction model. Output: `models/lstm_model.h5`

### Step 3: Train Random Forest
```bash
python src/04_random_forest_trainer.py
```
Trains the emergency classifier. Output: `models/rf_classifier.pkl`

### Step 4: Run Simulation
```bash
python src/06_realtime_simulation.py

# With options:
python src/06_realtime_simulation.py --duration 300 --mission patrol --ai
```

### Step 5: Create Dashboard
```bash
python src/07_dashboard.py
```
Creates interactive dashboard at `outputs/dashboard.html`

### Step 6: Generate Report
```bash
python src/08_mission_report.py
```
Creates text report at `outputs/mission_report.txt`

### Step 7: 3D Visualization (Optional)
```bash
python src/05_visualization_3d.py
```

## 🔧 Testing Individual Components

### Test Physics Engine
```bash
python src/01_submarine_physics.py
```

### Test Data Generator
```bash
python src/02_data_generator.py
```

### Test 3D Visualization
```bash
python src/05_visualization_3d.py
```

## 📊 Output Files

After running the complete pipeline, you'll have:

```
submarine_digital_twin/
├── data/
│   └── submarine_training_data.csv      # Generated dataset
├── models/
│   ├── lstm_model.h5                    # LSTM predictor
│   ├── lstm_scalers.pkl                 # LSTM normalization
│   ├── lstm_config.json                 # LSTM configuration
│   ├── rf_classifier.pkl                # Random Forest model
│   └── rf_scaler.pkl                    # RF normalization
└── outputs/
    ├── simulation_results.csv           # Simulation data
    ├── simulation_results_alerts.txt    # Alert log
    ├── submarine_3d.html                # 3D visualization
    ├── dashboard.html                   # Interactive dashboard
    ├── mission_report.txt               # Text report
    ├── lstm_training_history.png        # Training curves
    └── rf_feature_importance.png        # Feature analysis
```

## 🎯 Viewing Results

1. **Dashboard**: Open `outputs/dashboard.html` in any web browser
2. **3D Submarine**: Open `outputs/submarine_3d.html` in web browser
3. **Mission Report**: View `outputs/mission_report.txt` in text editor

## ⚙️ Customization

### Modify Mission Parameters

Edit `src/06_realtime_simulation.py`:

```python
# Change mission profile
mission_depth = [0, 100, 200, 300, 200, 100, 0]  # Your depths
mission_speed = [0, 10, 15, 12, 10, 5, 0]        # Your speeds
```

### Adjust Model Parameters

Edit `src/03_lstm_trainer.py`:

```python
lstm = LSTMPredictor(
    look_back=20,           # Window size
    prediction_horizon=10   # How far ahead to predict
)
```

### Change Dataset Size

Edit `src/02_data_generator.py`:

```python
dataset = generator.generate_dataset(n_missions=25)  # Number of missions
```

## 🐛 Troubleshooting

### Issue: "No module named 'tensorflow'"
**Solution**: 
```bash
pip install tensorflow
```

### Issue: "Data file not found"
**Solution**: Run data generator first:
```bash
python src/02_data_generator.py
```

### Issue: "Model file not found"
**Solution**: Train models first:
```bash
python src/03_lstm_trainer.py
python src/04_random_forest_trainer.py
```

### Issue: Import errors with src modules
**Solution**: Make sure you're running from the project root directory:
```bash
cd submarine_digital_twin
python main.py
```

## 💻 System Requirements

- **Python**: 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **Disk Space**: 500MB for project + outputs
- **OS**: Windows, macOS, or Linux

## 📚 Project Structure

```
src/
├── 01_submarine_physics.py      # Core physics simulation
├── 02_data_generator.py         # Dataset creation
├── 03_lstm_trainer.py           # Time series prediction
├── 04_random_forest_trainer.py  # Classification model
├── 05_visualization_3d.py       # 3D rendering
├── 06_realtime_simulation.py    # Mission simulation
├── 07_dashboard.py              # Monitoring interface
└── 08_mission_report.py         # Report generation
```

## 🎓 For Presentations

### Key Points to Highlight:

1. **Physics Accuracy**: Real submarine equations (hydrostatic pressure, hull stress)
2. **AI Integration**: LSTM for prediction + Random Forest for classification
3. **Real-time Monitoring**: Live dashboard with comprehensive metrics
4. **Mission Scenarios**: Multiple operational profiles (patrol, transit, stealth)
5. **Safety Analysis**: Automated alert system and risk assessment

### Demo Flow:

1. Show `main.py` output (complete pipeline)
2. Open dashboard in browser (live visualization)
3. Display 3D submarine (interactive model)
4. Review mission report (professional output)
5. Explain AI models (prediction accuracy)

## 📞 Support

For issues or questions, refer to:
- README.md - Project overview
- This file (INSTALLATION.md) - Setup guide
- Code comments - Inline documentation

## ✅ Verification

To verify installation:

```bash
# Test all imports
python -c "import numpy, pandas, tensorflow, sklearn, plotly; print('✅ All packages installed')"

# Quick test run
python main.py --quick
```

If you see "✅ All systems operational. Project complete!" - you're ready to go!
