# 📁 Complete File Reference

## Project Structure Overview

```
submarine_digital_twin/
├── 📄 main.py                          # Main execution script
├── 📄 requirements.txt                 # Python dependencies
├── 📄 README.md                        # Project overview
├── 📄 INSTALLATION.md                  # Setup instructions
├── 📄 PROJECT_SUMMARY.md               # Presentation guide
├── 📄 FILE_REFERENCE.md                # This file
├── 📁 src/                             # Source code
│   ├── 01_submarine_physics.py        # Physics engine
│   ├── 02_data_generator.py           # Data generation
│   ├── 03_lstm_trainer.py             # LSTM training
│   ├── 04_random_forest_trainer.py    # RF training
│   ├── 05_visualization_3d.py         # 3D rendering
│   ├── 06_realtime_simulation.py      # Simulation
│   ├── 07_dashboard.py                # Dashboard
│   └── 08_mission_report.py           # Reports
├── 📁 data/                            # Generated data (created on run)
├── 📁 models/                          # AI models (created on run)
├── 📁 outputs/                         # Results (created on run)
└── 📁 docs/                            # Documentation (optional)
```

---

## 📋 Detailed File Descriptions

### Core Files

#### **main.py**
- **Purpose**: Main execution script for complete pipeline
- **Usage**: `python main.py [--quick] [--skip-training]`
- **What it does**:
  1. Generates training data
  2. Trains AI models
  3. Runs simulation
  4. Creates visualizations
  5. Generates reports
- **When to use**: When you want to run everything at once
- **Dependencies**: All src files

---

#### **requirements.txt**
- **Purpose**: Lists all Python package dependencies
- **Usage**: `pip install -r requirements.txt`
- **Contents**:
  - numpy (numerical operations)
  - pandas (data manipulation)
  - tensorflow (deep learning)
  - scikit-learn (machine learning)
  - plotly (interactive visualization)
  - matplotlib (static plots)
  - scipy (scientific computing)

---

### Documentation Files

#### **README.md**
- **Purpose**: Project overview and quick start
- **Audience**: First-time users
- **Contains**:
  - Project description
  - Features list
  - Installation instructions
  - Usage examples
  - Technical details

---

#### **INSTALLATION.md**
- **Purpose**: Detailed setup and usage guide
- **Audience**: Users setting up the project
- **Contains**:
  - Step-by-step installation
  - Individual component execution
  - Troubleshooting guide
  - Customization options
  - Output file descriptions

---

#### **PROJECT_SUMMARY.md**
- **Purpose**: Academic presentation guide
- **Audience**: Students preparing for viva/defense
- **Contains**:
  - Technical innovations
  - Architecture overview
  - Results and performance
  - Presentation tips
  - Q&A preparation

---

#### **FILE_REFERENCE.md** (This File)
- **Purpose**: Complete file documentation
- **Audience**: Developers and maintainers
- **Contains**:
  - File structure
  - Detailed descriptions
  - Usage information
  - Dependencies

---

### Source Code Files (`src/`)

#### **01_submarine_physics.py**
- **Purpose**: Core physics simulation engine
- **Class**: `SubmarinePhysics`
- **Key Methods**:
  - `reset_state()`: Initialize submarine
  - `update()`: Update physics simulation
  - `calculate_hull_stress()`: Stress calculations
  - `get_safety_score()`: Safety assessment
  - `check_critical_alerts()`: Alert generation
- **Physics Implemented**:
  - Hydrostatic pressure
  - Hull stress (thin-walled vessel theory)
  - Thermal dynamics
  - Power consumption
  - Life support systems
- **Run standalone**: `python src/01_submarine_physics.py`
- **Output**: Test simulation results
- **Dependencies**: numpy

---

#### **02_data_generator.py**
- **Purpose**: Generate realistic training data
- **Class**: `MissionDataGenerator`
- **Key Methods**:
  - `generate_dataset()`: Create complete dataset
  - `generate_single_mission()`: Single mission data
  - `inject_anomalies()`: Add failure scenarios
- **Mission Types**:
  - Deep Patrol
  - Fast Transit
  - Stealth Operation
  - Training Exercise
  - Emergency Dive
- **Run standalone**: `python src/02_data_generator.py`
- **Output**: `data/submarine_training_data.csv`
- **Dependencies**: numpy, pandas, submarine_physics

---

#### **03_lstm_trainer.py**
- **Purpose**: Train LSTM prediction model
- **Class**: `LSTMPredictor`
- **Key Methods**:
  - `build_model()`: Create LSTM architecture
  - `train()`: Train the model
  - `predict()`: Make predictions
  - `save_model()`: Save trained model
- **Model Architecture**:
  - Input: (20 timesteps, 10 features)
  - LSTM layers: 128 → 64 → 32 units
  - Output: Hull stress prediction
- **Run standalone**: `python src/03_lstm_trainer.py`
- **Output**: 
  - `models/lstm_model.h5`
  - `models/lstm_scalers.pkl`
  - `outputs/lstm_training_history.png`
- **Dependencies**: tensorflow, sklearn, matplotlib

---

#### **04_random_forest_trainer.py**
- **Purpose**: Train emergency classification model
- **Class**: `EmergencyClassifier`
- **Key Methods**:
  - `train()`: Train Random Forest
  - `predict()`: Classify emergency status
  - `plot_feature_importance()`: Visualize features
- **Model Configuration**:
  - Estimators: 100 trees
  - Features: 7 operational parameters
  - Output: Safe/Emergency classification
- **Run standalone**: `python src/04_random_forest_trainer.py`
- **Output**:
  - `models/rf_classifier.pkl`
  - `models/rf_scaler.pkl`
  - `outputs/rf_feature_importance.png`
- **Dependencies**: sklearn, matplotlib

---

#### **05_visualization_3d.py**
- **Purpose**: Create 3D submarine visualization
- **Key Functions**:
  - `create_3d_submarine()`: Generate 3D model
  - `save_3d_visualization()`: Save to HTML
- **Features**:
  - Interactive 3D submarine model
  - Stress-based color mapping
  - Conning tower and propeller
  - Ocean environment
- **Run standalone**: `python src/05_visualization_3d.py`
- **Output**: `outputs/submarine_3d.html`
- **Dependencies**: plotly, numpy

---

#### **06_realtime_simulation.py**
- **Purpose**: Run mission simulation
- **Key Functions**:
  - `run_simulation()`: Basic simulation
  - `run_ai_simulation()`: AI-powered simulation
  - `save_simulation_results()`: Save data
- **Mission Profiles**:
  - patrol, transit, stealth, training
- **Features**:
  - Real-time state updates
  - AI predictions (if models available)
  - Alert generation
- **Run standalone**: `python src/06_realtime_simulation.py [options]`
- **Options**:
  - `--duration 200`: Simulation time
  - `--mission patrol`: Mission type
  - `--ai`: Use AI predictions
- **Output**:
  - `outputs/simulation_results.csv`
  - `outputs/simulation_results_alerts.txt`
- **Dependencies**: numpy, pandas, tensorflow (optional)

---

#### **07_dashboard.py**
- **Purpose**: Create monitoring dashboard
- **Key Functions**:
  - `create_dashboard()`: Build dashboard
  - `save_dashboard()`: Save to HTML
- **Dashboard Panels**:
  1. Depth Profile
  2. Speed & Temperature
  3. Hull Stress with AI Predictions
  4. Resource Levels
  5. Position Tracking
  6. Safety Score Timeline
- **Run standalone**: `python src/07_dashboard.py`
- **Output**: `outputs/dashboard.html`
- **Dependencies**: plotly, pandas

---

#### **08_mission_report.py**
- **Purpose**: Generate mission analysis report
- **Key Functions**:
  - `generate_mission_report()`: Create report text
  - `save_mission_report()`: Save to file
- **Report Sections**:
  - Mission Summary
  - Operational Parameters
  - Safety Metrics
  - Resource Consumption
  - Mission Status
  - Recommendations
- **Run standalone**: `python src/08_mission_report.py`
- **Output**: `outputs/mission_report.txt`
- **Dependencies**: pandas, numpy

---

## 🔄 Execution Flow

### Complete Pipeline (main.py)
```
1. Data Generation (02) → 2. LSTM Training (03) → 3. RF Training (04)
                                    ↓
4. Simulation (06) → 5. 3D Viz (05) → 6. Dashboard (07) → 7. Report (08)
```

### Individual Execution
```
Any file can be run standalone:
python src/XX_filename.py
```

---

## 📦 Generated Files (After Running)

### Data Directory (`data/`)
- **submarine_training_data.csv**: Training dataset
  - Rows: 10,000+
  - Columns: 20+ features
  - Size: ~5-10 MB

### Models Directory (`models/`)
- **lstm_model.h5**: LSTM neural network
- **lstm_scalers.pkl**: LSTM normalization
- **lstm_config.json**: LSTM configuration
- **rf_classifier.pkl**: Random Forest model
- **rf_scaler.pkl**: RF normalization

### Outputs Directory (`outputs/`)
- **simulation_results.csv**: Simulation data
- **simulation_results_alerts.txt**: Alert log
- **submarine_3d.html**: Interactive 3D view
- **dashboard.html**: Monitoring dashboard
- **mission_report.txt**: Analysis report
- **lstm_training_history.png**: Training curves
- **rf_feature_importance.png**: Feature analysis

---

## 🎯 Quick Reference

### To Run Complete Project:
```bash
python main.py
```

### To Run Quick Test:
```bash
python main.py --quick
```

### To Generate Data Only:
```bash
python src/02_data_generator.py
```

### To Train Models Only:
```bash
python src/03_lstm_trainer.py
python src/04_random_forest_trainer.py
```

### To Run Simulation Only:
```bash
python src/06_realtime_simulation.py --ai
```

### To View Results:
- Open `outputs/dashboard.html` in browser
- Open `outputs/submarine_3d.html` in browser
- Read `outputs/mission_report.txt`

---

## 📊 File Dependencies

```
main.py
├── 02_data_generator.py
│   └── 01_submarine_physics.py
├── 03_lstm_trainer.py
│   └── (uses data/submarine_training_data.csv)
├── 04_random_forest_trainer.py
│   └── (uses data/submarine_training_data.csv)
├── 06_realtime_simulation.py
│   ├── 01_submarine_physics.py
│   └── (optional: models from 03 & 04)
├── 05_visualization_3d.py
│   └── 01_submarine_physics.py
├── 07_dashboard.py
│   └── 01_submarine_physics.py
└── 08_mission_report.py
    └── 01_submarine_physics.py
```

---

## 💾 Total Project Size

**Source Code**: ~50 KB
**Documentation**: ~100 KB
**After Execution**:
- Data: ~10 MB
- Models: ~50 MB
- Outputs: ~5 MB
**Total**: ~65 MB

---

## ✅ Checklist for Complete Setup

- [ ] All source files (8 Python files)
- [ ] Documentation files (4 MD files)
- [ ] requirements.txt
- [ ] main.py
- [ ] Created directories (data/, models/, outputs/)
- [ ] Installed dependencies (`pip install -r requirements.txt`)
- [ ] Tested with `python main.py --quick`

---

**Last Updated**: February 2026
**Version**: 1.0
**Status**: Production Ready
