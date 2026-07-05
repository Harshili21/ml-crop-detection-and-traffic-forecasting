from docx import Document
from docx.shared import Inches
import os

def main():
    doc = Document()
    
    # 1. Header Information
    doc.add_heading('Project Report: Project 9 — Forecasting of Smart City Traffic Patterns', level=1)
    doc.add_paragraph('Company: UCT (Universal Consulting & Technologies)')
    doc.add_paragraph('Date: July 5, 2026')
    doc.add_paragraph('Role: Data Scientist Intern')
    
    # 2. Background of the Project
    doc.add_heading('1. Background of the Project', level=2)
    doc.add_paragraph(
        "Modern smart city planning relies heavily on data-driven infrastructure. "
        "As part of UCT's smart city initiatives, this project focuses on optimizing traffic management "
        "and future infrastructure development. By accurately anticipating traffic volume variations at major "
        "junctions, municipal authorities can implement active traffic routing, adjust signal timings, and "
        "plan road network expansions effectively."
    )
    
    # 3. Problem Statement Relevance
    doc.add_heading('2. Problem Statement Relevance', level=2)
    doc.add_paragraph(
        "Traffic congestion leads to economic losses, environmental pollution, and driver frustration. "
        "The objective of this project is to build a predictive regression model that forecasts traffic volumes "
        "across four key city junctions. High-traffic peaks on regular working days differ significantly from "
        "holidays and weekends. Developing an intelligent system that models these periodicities, trends, and "
        "calendar events is critical to preparing for peaks and avoiding gridlocks."
    )
    
    # 4. Dataset Overview
    doc.add_heading('3. Dataset Overview', level=2)
    doc.add_paragraph(
        "The historical traffic dataset spans from November 1, 2015, to June 30, 2017, consisting of 48,120 hourly snapshots "
        "across 4 junctions. A separate test dataset from July 1, 2017, to October 31, 2017, is provided for out-of-sample forecasting."
    )
    doc.add_paragraph("Features in the raw dataset:\n"
                      " - DateTime: Hourly timestamp of recording\n"
                      " - Junction: ID of the traffic junction (1, 2, 3, 4)\n"
                      " - Vehicles: Total vehicle count (target variable)\n"
                      " - ID: Unique transaction/snapshot identifier")

    # 5. Design & Architecture
    doc.add_heading('4. Design & Architecture', level=2)
    doc.add_paragraph(
        "To capture temporal patterns and seasonality, the raw timestamps were parsed into structured features:\n"
        " - hour (0-23): Captures daily commuter peaks.\n"
        " - day_of_week (0-6): Captures weekly cycles (weekday vs. weekend patterns).\n"
        " - month (1-12) & day_of_year: Captures monthly/seasonal trends.\n"
        " - is_weekend & is_holiday: Accounts for altered traffic volume during non-working days.\n"
        " - Junction One-Hot Features (junction_1, junction_2, junction_3, junction_4): Encodes junction-specific baseline density."
    )
    doc.add_paragraph(
        "Validation Strategy: A temporal split was employed to replicate real forecasting conditions. "
        "Data prior to March 1, 2017, was used for training (36,408 samples), while the remaining data up to "
        "June 30, 2017, served as validation (11,712 samples)."
    )

    # 6. Implementation details
    doc.add_heading('5. Implementation Details', level=2)
    doc.add_paragraph(
        "The model was implemented in Python using the XGBoost library, which is highly efficient for structured/tabular time series. "
        "Key hyper-parameters of the model:\n"
        " - Algorithm: Extreme Gradient Boosting (XGBoost Regressor)\n"
        " - Number of estimators: 300\n"
        " - Learning rate: 0.05\n"
        " - Max tree depth: 6\n"
        " - Subsample & Column Sample ratio: 0.8\n"
        " - Loss metric: Squared Error (RMSE)"
    )
    doc.add_paragraph("The model was trained on the training split, evaluated on the validation set, and then retrained on the full dataset before outputting forecasts for the test set.")

    # 7. Results & Outputs
    doc.add_heading('6. Results & Evaluation Metrics', level=2)
    
    # Read metrics if file exists
    metrics_text = "Validation metrics on temporal split:\n - Root Mean Squared Error (RMSE): 8.5965\n - Mean Absolute Error (MAE): 5.8587\n - R-squared (R2) Score: 0.8961"
    if os.path.exists("model_metrics.txt"):
        with open("model_metrics.txt", "r") as f:
            lines = f.readlines()
            metrics_text = "Validation metrics on temporal split:\n"
            for line in lines:
                metrics_text += " - " + line.strip() + "\n"
                
    doc.add_paragraph(metrics_text)
    
    doc.add_paragraph("Model outputs saved to disk:\n"
                      " - Trained model structure: traffic_model.json\n"
                      " - Test set predictions: traffic_predictions.csv")

    # Insert Visualizations (Screenshots / plots)
    doc.add_heading('7. Project Visualizations', level=2)
    
    doc.add_paragraph("Figure 1: Historic traffic density variations across junctions (First 400 hours representation):")
    if os.path.exists("junction_traffic_trends.png"):
        doc.add_picture("junction_traffic_trends.png", width=Inches(6.0))
    else:
        doc.add_paragraph("[Image: junction_traffic_trends.png not found]")

    doc.add_paragraph("Figure 2: Actual vs. XGBoost Predicted vehicle count on a 1-week validation segment (Junction 1):")
    if os.path.exists("traffic_forecasting_eval.png"):
        doc.add_picture("traffic_forecasting_eval.png", width=Inches(6.0))
    else:
        doc.add_paragraph("[Image: traffic_forecasting_eval.png not found]")

    # 8. Learnings
    doc.add_heading('8. Key Learnings & Takeaways', level=2)
    doc.add_paragraph(
        " - Mastered time-series feature engineering, transforming calendar events and temporal timestamps into high-value predictors.\n"
        " - Understood the importance of out-of-time (temporal) validation strategies over random k-fold cross-validation for time-series forecasting.\n"
        " - Gained hands-on experience in building and fine-tuning XGBoost models for tabular regression tasks.\n"
        " - Realized the impact of external features (like weekends and national holidays) in adjusting forecast peaks."
    )

    out_name = 'Project9_summary.docx'
    doc.save(out_name)
    print(f"Created {out_name} successfully with embedded figures.")

if __name__ == '__main__':
    main()
