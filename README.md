# Machine Learning Internship Projects

Welcome to the ML Internship Projects repository! This repository contains the code, data, and documentation developed during my internship at **UCT (Universal Consulting & Technologies)** in the Machine Learning Division.

The work is split into two primary industrial applications:
1. **Project 5**: Crop and Weed Detection (Computer Vision / Precision Agriculture)
2. **Project 9**: Forecasting Smart City Traffic Patterns (Time-Series Forecasting / Smart Cities)

---

## 📌 Table of Contents
- [Project 5: Crop and Weed Detection](#-project-5-crop-and-weed-detection)
- [Project 9: Forecasting Smart City Traffic Patterns](#-project-9-forecasting-smart-city-traffic-patterns)
- [📁 Repository Structure](#-repository-structure)
- [🚀 How to Run the Projects](#-how-to-run-the-projects)
- [📊 Evaluation Reports](#-evaluation-reports)

---

## 🌾 Project 5: Crop and Weed Detection
Weed infestation is a primary concern in sesame cultivation, competing for resources like soil nutrients, water, and sunlight. Traditional blanket spraying of herbicides is both economically inefficient and environmentally harmful. This project addresses the challenge by developing an automated object detection model that distinguishes crop plants from weeds, facilitating targeted spraying.

### Key Details:
- **Dataset**: Expanded from 546 raw filtered images to **1,300 augmented images** with bounding box annotations.
- **Model**: Custom fine-tuned **YOLOv8 Nano (YOLOv8n)** for fast real-time inference on edge devices.
- **Training Configuration**:
  - Epochs: 50
  - Batch Size: 16
  - Input Resolution: 512x512 pixels
- **Deliverables & Output**:
  - Training metrics, curves, and labels representation are saved under: `Project5_Ag_Crop and weed detection/Project5_Ag_Crop and weed detection/runs/detect/crop_weed_yolov8/`
  - Training script: `train_crop.py`

---

## 🚦 Project 9: Forecasting Smart City Traffic Patterns
To assist municipal governments in urban network planning and traffic management, this project models and predicts traffic volume fluctuations across four major city junctions. It handles complex seasonalities, daily commute peaks, and calendar variations (weekends and public holidays).

### Key Details:
- **Dataset**: Historic snapshots containing **48,120 rows** of hourly traffic counts.
- **Model**: **XGBoost Regressor** with hyperparameters tuned for tabular time-series data:
  - Estimators: 300
  - Learning Rate: 0.05
  - Max Depth: 6
  - Subsample: 0.8
- **Validation Strategy**: Strict **Temporal Split** (Train on data before March 1, 2017; Validate on data from March 1, 2017, onwards) to mimic real-world forecasting conditions.
- **Validation Metrics**:
  - **RMSE**: `8.5965`
  - **MAE**: `5.8587`
  - **R² Score**: `0.8961` (explaining ~90% of the variance)
- **Deliverables & Output**:
  - Model weights structure saved to: `traffic_model.json`
  - Test set predictions saved to: `traffic_predictions.csv`
  - Visualizations comparing ground truth vs. forecasts are saved under the project directory.

---

## 📁 Repository Structure

```directory
├── Harshili_Week-01.docx                  # Internship progress report (MS Word)
├── Harshili_Week-01.pdf                   # Internship progress report (PDF format)
├── Weekly Report format UPDATED.docx      # Template used for reporting
├── Project5_Ag_Crop and weed detection/   # Project 5 Workspace
│   └── Project5_Ag_Crop and weed detection/
│       ├── train_crop.py                  # Model training script
│       ├── create_summary_doc.py          # Summary generation script
│       ├── fill_weekly_template.py        # Report auto-population script
│       ├── dataset.yaml                   # YOLO dataset configuration
│       ├── classes.txt                    # Label classes (crop, weed)
│       ├── runs/                          # YOLO training outputs and curves
│       └── ...
└── Project9_smart-city-traffic-patterns/  # Project 9 Workspace
    └── Project9_smart-city-traffic-patterns/
        ├── train_traffic.py               # XGBoost training & forecasting script
        ├── traffic_eda.py                 # Exploratory data analysis script
        ├── create_summary_doc_project9.py # Summary report script
        ├── fill_weekly_template_project9.py # Report populator script
        ├── junction_traffic_trends.png    # EDA visualization
        ├── traffic_forecasting_eval.png   # Validation visualization
        ├── traffic_predictions.csv        # Final test set forecasts
        └── traffic_model.json             # Serialized model
```

---

## 🚀 How to Run the Projects

### Prerequisites
Install the required packages in your Python environment:
```bash
pip install ultralytics xgboost pandas numpy matplotlib scikit-learn python-docx
```

### Running Project 5 (Crop Detection)
To train the YOLOv8 model, run the training script:
```bash
cd "Project5_Ag_Crop and weed detection/Project5_Ag_Crop and weed detection"
python train_crop.py
```

### Running Project 9 (Traffic Forecasting)
To execute the data preprocessing, temporal feature extraction, model training, and forecasting script:
```bash
cd "Project9_smart-city-traffic-patterns/Project9_smart-city-traffic-patterns"
python train_traffic.py
```

---

## 📊 Evaluation Reports
The detailed weekly internship report highlighting progress, features, configurations, and result summaries is available as **[Harshili_Week-01.pdf](Harshili_Week-01.pdf)** in the root of the repository.

---

## 👥 Connect with Me
- **LinkedIn**: [Harshili Patni](https://www.linkedin.com/in/harshili-patni)
- **GitHub**: [Harshili21](https://github.com/Harshili21)
