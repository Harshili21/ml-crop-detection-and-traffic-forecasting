from docx import Document
import os

# Load the template from the parent folder (two levels up)
template_name = os.path.join('..', '..', 'Weekly Report format UPDATED.docx')
output_name = 'Weekly_Report_filled.docx'

summary_text = {
    'title': 'Weekly Report — Project 9: Forecasting of Smart City Traffic Patterns',
    'date': 'July 5, 2026',
    'dataset_overview': [
        'Total historic training data: 48,120 rows (hourly data across 4 junctions)',
        'Test forecasting horizon: 11,808 rows (July 1, 2017 — October 31, 2017)',
        'Features: DateTime, Junction, ID, Vehicles'
    ],
    'features_added': (
        "hour (0-23), day_of_week (0-6), day_of_month (1-31), month (1-12), year,\n"
        "day_of_year, is_weekend (0/1), is_holiday (0/1), and junction identity one-hot features."
    ),
    'training': [
        'Script: train_traffic.py',
        'Command: python train_traffic.py',
        'Validation Strategy: Temporal split (Train < March 1, 2017; Val >= March 1, 2017)',
        'Model Config: XGBoost Regressor, n_estimators=300, learning_rate=0.05, max_depth=6'
    ],
    'results': [
        'Validation RMSE: 8.5965',
        'Validation MAE: 5.8587',
        'Validation R2 Score: 0.8961 (explains ~90% variance)',
        'Prediction Output: traffic_predictions.csv (containing final forecasts for test set)',
        'Model Weights saved: traffic_model.json'
    ],
    'notes': [
        'Junction 1 exhibits the highest traffic density peaks.',
        'Extracted temporal indicators (weekends & holidays) significantly improved peak prediction accuracy.',
        'Output predictions were clipped to be non-negative (since traffic cannot be negative).'
    ]
}

try:
    if os.path.exists(template_name):
        doc = Document(template_name)
        print(f"Loaded template from: {template_name}")
    else:
        doc = Document()
        print(f"Template not found at {template_name}; creating document from scratch.")
except Exception as e:
    doc = Document()
    print(f"Error loading template: {e}; creating document from scratch.")

# Append summary sections
doc.add_heading(summary_text['title'], level=1)
doc.add_paragraph(f"Date: {summary_text['date']}")

doc.add_heading('I. Dataset & Project Overview', level=2)
for line in summary_text['dataset_overview']:
    doc.add_paragraph(line)

doc.add_heading('II. Feature Engineering Details', level=2)
doc.add_paragraph(summary_text['features_added'])

doc.add_heading('III. Model Training Details', level=2)
for line in summary_text['training']:
    doc.add_paragraph(line)

doc.add_heading('IV. Results & Deliverables', level=2)
for line in summary_text['results']:
    doc.add_paragraph(line)

doc.add_heading('V. Key Observations & Notes', level=2)
for line in summary_text['notes']:
    doc.add_paragraph(line)

# Save filled document
doc.save(output_name)
print(f"Saved filled weekly report to '{output_name}'")
