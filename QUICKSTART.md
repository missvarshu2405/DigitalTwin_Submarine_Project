# ⚡ Quick Start Guide

## 🚀 Get Running in 3 Steps

### Step 1: Install Dependencies (30 seconds)
```bash
pip install numpy pandas matplotlib plotly scikit-learn tensorflow scipy seaborn
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

### Step 2: Run the Project (5-10 minutes)
```bash
python main.py
```

That's it! The program will:
- ✅ Generate 10,000 training samples
- ✅ Train 2 AI models
- ✅ Run a submarine mission simulation
- ✅ Create 3D visualization
- ✅ Build interactive dashboard
- ✅ Generate comprehensive report

### Step 3: View Results
Open in your web browser:
- `outputs/dashboard.html` - Interactive monitoring dashboard
- `outputs/submarine_3d.html` - 3D submarine visualization

Read in text editor:
- `outputs/mission_report.txt` - Detailed mission analysis

---

## ⚡ Super Quick Test (1 minute)
```bash
python main.py --quick
```
Uses smaller dataset for faster testing.

---

## 📁 What You Get

After running, you'll have:

```
submarine_digital_twin/
├── data/
│   └── submarine_training_data.csv   ← 10,000 training samples
├── models/
│   ├── lstm_model.h5                 ← Hull stress predictor
│   └── rf_classifier.pkl             ← Emergency classifier
└── outputs/
    ├── dashboard.html                ← Interactive dashboard ⭐
    ├── submarine_3d.html             ← 3D visualization ⭐
    ├── mission_report.txt            ← Mission analysis ⭐
    └── simulation_results.csv        ← Raw data
```

---

## 🎯 What It Does

### 1. Submarine Physics Engine
Simulates a real submarine with:
- Depth control
- Speed management
- Hull stress calculations
- Life support systems
- Reactor power
- Battery and fuel

### 2. AI Models
**LSTM Neural Network**: Predicts hull stress 10 seconds ahead
**Random Forest**: Classifies emergency situations

### 3. Mission Simulation
Runs realistic submarine missions with:
- Different depths (0-500m)
- Various speeds (0-25 knots)
- Multiple mission types (patrol, transit, stealth)
- Automatic alerts for dangers

### 4. Visualizations
- **3D Submarine**: Interactive model with stress coloring
- **Dashboard**: 6 charts showing all critical metrics
- **Reports**: Professional mission analysis

---

## 🔧 Common Commands

### Run Everything
```bash
python main.py
```

### Run Fast Version
```bash
python main.py --quick
```

### Skip Training (use existing models)
```bash
python main.py --skip-training
```

### Run Individual Components
```bash
# Generate data only
python src/02_data_generator.py

# Train LSTM only
python src/03_lstm_trainer.py

# Train Random Forest only
python src/04_random_forest_trainer.py

# Run simulation only
python src/06_realtime_simulation.py

# Create dashboard only
python src/07_dashboard.py

# Generate report only
python src/08_mission_report.py
```

---

## ❓ Troubleshooting

**Problem**: "No module named 'tensorflow'"
**Solution**: `pip install tensorflow`

**Problem**: "Data file not found"
**Solution**: Run `python src/02_data_generator.py` first

**Problem**: "Model file not found"
**Solution**: Train models with `python src/03_lstm_trainer.py` and `python src/04_random_forest_trainer.py`

**Problem**: Import errors
**Solution**: Make sure you're in the project root directory

---

## 📊 Expected Output

When you run `python main.py`, you'll see:

```
╔════════════════════════════════════════════════════════════╗
║         🚢 SUBMARINE DIGITAL TWIN                          ║
║    Complete AI & ML Pipeline Execution                    ║
╚════════════════════════════════════════════════════════════╝

======================================================================
  STEP 1: DATA GENERATION
======================================================================

🚢 GENERATING SUBMARINE OPERATIONAL DATASET
📋 Generating missions...
✅ DATASET GENERATION COMPLETE

======================================================================
  STEP 2: LSTM MODEL TRAINING
======================================================================

🧠 Training LSTM predictor...
✅ LSTM TRAINING COMPLETE

======================================================================
  STEP 3: RANDOM FOREST CLASSIFIER TRAINING
======================================================================

🌲 Training Random Forest...
✅ RANDOM FOREST TRAINING COMPLETE

[... and so on ...]

✅ All systems operational. Project complete!
```

---

## 🎓 For Presentation

**Main Demo File**: `main.py`
**Show in Browser**: `outputs/dashboard.html` and `outputs/submarine_3d.html`
**Explain**: AI models predict failures before they happen!

### 30-Second Pitch:
*"This is an AI-powered digital twin of a submarine. It uses deep learning to predict hull stress 10 seconds ahead and classifies emergency situations in real-time. The system monitors depth, speed, temperature, and resources, providing live alerts and comprehensive mission reports."*

---

## ⏱️ Time Estimates

| Task | Quick Mode | Normal Mode |
|------|------------|-------------|
| Installation | 30 sec | 30 sec |
| Data Generation | 30 sec | 1-2 min |
| LSTM Training | 1-2 min | 3-5 min |
| RF Training | 10 sec | 20 sec |
| Simulation | 20 sec | 30 sec |
| Visualization | 5 sec | 10 sec |
| **Total** | **~3 min** | **~7 min** |

---

## 🎯 What Makes This Special?

✨ **Real Physics**: Uses actual submarine engineering equations
✨ **AI Integration**: LSTM + Random Forest working together
✨ **Interactive**: Live 3D visualization and dashboard
✨ **Professional**: Publication-quality outputs
✨ **Complete**: End-to-end automated pipeline

---

## 📚 Need More Help?

- **README.md** - Full project overview
- **INSTALLATION.md** - Detailed setup guide
- **PROJECT_SUMMARY.md** - Academic presentation guide
- **FILE_REFERENCE.md** - Complete file documentation

---

## ✅ Success Checklist

After running `python main.py`, verify:

- [ ] Program completed without errors
- [ ] `data/` folder has CSV file
- [ ] `models/` folder has .h5 and .pkl files
- [ ] `outputs/` folder has HTML and TXT files
- [ ] Can open `dashboard.html` in browser
- [ ] Can open `submarine_3d.html` in browser

If all checked ✅ - You're ready to present! 🎉

---

**Need Help?** All code is well-commented. Read the files for detailed explanations.

**First Time?** Just run `python main.py` and watch the magic happen! ✨
