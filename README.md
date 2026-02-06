# 🚢 Advanced Digital Twin Submarine - AI & ML Project

## Overview
AI-powered digital twin framework for autonomous naval submarine monitoring and mission optimization using deep learning and advanced physics simulation.

## Features
- **Real-time Physics Engine**: Accurate submarine dynamics simulation
- **LSTM Predictor**: Predicts hull stress 10 seconds ahead
- **Random Forest Classifier**: Classifies emergency situations
- **3D Visualization**: Interactive submarine rendering with stress mapping
- **Mission Simulation**: Realistic operational scenarios
- **Real-time Dashboard**: Comprehensive monitoring interface
- **Automated Reporting**: Detailed mission analysis

## Project Structure
```
submarine_digital_twin/
├── src/
│   ├── 01_submarine_physics.py      # Physics engine
│   ├── 02_data_generator.py         # Dataset generation
│   ├── 03_lstm_trainer.py           # LSTM model training
│   ├── 04_random_forest_trainer.py  # Classification model
│   ├── 05_visualization_3d.py       # 3D submarine rendering
│   ├── 06_realtime_simulation.py    # Live simulation
│   ├── 07_dashboard.py              # Interactive dashboard
│   └── 08_mission_report.py         # Report generation
├── data/                            # Generated datasets
├── models/                          # Trained AI models
├── outputs/                         # Results & visualizations
├── docs/                            # Documentation
├── requirements.txt                 # Dependencies
├── main.py                          # Main execution script
└── README.md                        # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup
```bash
# Install dependencies
pip install -r requirements.txt
```

## Usage

### Quick Start
```bash
# Run the complete pipeline
python main.py
```

### Step-by-Step Execution
```bash
# 1. Generate training data
python src/02_data_generator.py

# 2. Train LSTM model
python src/03_lstm_trainer.py

# 3. Train Random Forest classifier
python src/04_random_forest_trainer.py

# 4. Run simulation
python src/06_realtime_simulation.py

# 5. Generate report
python src/08_mission_report.py
```

## Technical Details

### Physics Engine
- Hydrostatic pressure calculations
- Hull stress analysis (thin-walled pressure vessel theory)
- Thermal dynamics
- Propulsion modeling
- Life support systems

### Machine Learning Models

#### LSTM Network
- **Architecture**: 128→64→32 LSTM units with dropout
- **Input**: 20-second window of 10 features
- **Output**: Hull stress prediction 10 seconds ahead
- **Loss**: Huber loss (robust to outliers)

#### Random Forest Classifier
- **Trees**: 100 estimators
- **Features**: 7 operational parameters
- **Output**: Emergency/Safe classification
- **Accuracy**: ~95%

### Mission Types
1. Deep Patrol
2. Fast Transit
3. Stealth Operation
4. Training Exercise
5. Emergency Dive
6. Surface Patrol
7. Deep Dive Test
8. Combat Maneuvers

## Results
- **Dataset**: 10,000+ operational samples
- **Prediction Accuracy**: MAE < 5 MPa
- **Classification Accuracy**: 95%+
- **Real-time Performance**: 60+ FPS

## Author
Varshika

## License
MIT License

## Acknowledgments
Based on real naval submarine engineering principles and physics.
