import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import matplotlib.pyplot as plt
import seaborn as sns
import os

def load_data():
    train_path = "traffic.csv"
    test_path = os.path.join("smart-city-traffic-patterns", "datasets_8494_11879_test_BdBKkAj.csv")
    
    if not os.path.exists(train_path):
        raise FileNotFoundError(f"Missing training data: {train_path}")
    if not os.path.exists(test_path):
        raise FileNotFoundError(f"Missing test data: {test_path}")
        
    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)
    return train_df, test_df

def feature_engineering(df):
    # Make copy to avoid warnings
    df = df.copy()
    df['DateTime'] = pd.to_datetime(df['DateTime'])
    
    # Extract time features
    df['hour'] = df['DateTime'].dt.hour
    df['day_of_week'] = df['DateTime'].dt.dayofweek
    df['day_of_month'] = df['DateTime'].dt.day
    df['month'] = df['DateTime'].dt.month
    df['year'] = df['DateTime'].dt.year
    df['day_of_year'] = df['DateTime'].dt.dayofyear
    
    # Is weekend
    df['is_weekend'] = (df['day_of_week'] >= 5).astype(int)
    
    # Public holidays (mapping for 2015, 2016, 2017)
    holidays = [
        '2015-01-01', '2015-01-26', '2015-05-01', '2015-08-15', '2015-10-02', '2015-12-25',
        '2016-01-01', '2016-01-26', '2016-05-01', '2016-08-15', '2016-10-02', '2016-12-25',
        '2017-01-01', '2017-01-26', '2017-05-01', '2017-08-15', '2017-10-02', '2017-12-25'
    ]
    df['is_holiday'] = df['DateTime'].dt.strftime('%Y-%m-%d').isin(holidays).astype(int)
    
    # Junction is a key categorical feature. Let's do one-hot encoding or leave as-is for XGBoost (which handles numerical features).
    # Since XGBoost handles numbers, we'll keep Junction as label (1, 2, 3, 4) and also add one-hot encoded columns.
    for i in [1, 2, 3, 4]:
        df[f'junction_{i}'] = (df['Junction'] == i).astype(int)
        
    return df

def main():
    print("[1/6] Loading datasets...")
    train_df, test_df = load_data()
    
    print("[2/6] Performing feature engineering...")
    train_df = feature_engineering(train_df)
    test_df = feature_engineering(test_df)
    
    # List of features for the model
    features = [
        'hour', 'day_of_week', 'day_of_month', 'month', 'year', 'day_of_year',
        'is_weekend', 'is_holiday',
        'junction_1', 'junction_2', 'junction_3', 'junction_4'
    ]
    
    target = 'Vehicles'
    
    # Time-based validation split: last 4 months of training data
    # (Train ends on 2017-06-30. So validation will be 2017-03-01 to 2017-06-30)
    split_date = pd.to_datetime('2017-03-01')
    
    train_mask = train_df['DateTime'] < split_date
    val_mask = train_df['DateTime'] >= split_date
    
    X_train, y_train = train_df.loc[train_mask, features], train_df.loc[train_mask, target]
    X_val, y_val = train_df.loc[val_mask, features], train_df.loc[val_mask, target]
    
    print(f"      Train shape: {X_train.shape}, Validation shape: {X_val.shape}")
    
    print("[3/6] Training XGBoost Regressor model on validation split...")
    model = xgb.XGBRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=6,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )
    
    model.fit(
        X_train, y_train,
        eval_set=[(X_val, y_val)],
        verbose=50
    )
    
    # Evaluation
    val_preds = model.predict(X_val)
    val_rmse = np.sqrt(mean_squared_error(y_val, val_preds))
    val_mae = mean_absolute_error(y_val, val_preds)
    val_r2 = r2_score(y_val, val_preds)
    
    print("\n--- Validation Metrics ---")
    print(f"RMSE: {val_rmse:.4f}")
    print(f"MAE:  {val_mae:.4f}")
    print(f"R2:   {val_r2:.4f}")
    print("--------------------------\n")
    
    # Write metrics to a text file for summary references
    with open("model_metrics.txt", "w") as f:
        f.write(f"Validation Split Date: {split_date.strftime('%Y-%m-%d')}\n")
        f.write(f"Train samples: {len(X_train)}\n")
        f.write(f"Validation samples: {len(X_val)}\n")
        f.write(f"Validation RMSE: {val_rmse:.4f}\n")
        f.write(f"Validation MAE: {val_mae:.4f}\n")
        f.write(f"Validation R2 Score: {val_r2:.4f}\n")
    
    print("[4/6] Creating actual vs prediction evaluation plot...")
    plt.figure(figsize=(14, 7))
    # We plot a 10-day segment from validation set for readability (e.g. 240 hours)
    val_plot_df = train_df.loc[val_mask].copy()
    val_plot_df['Predictions'] = val_preds
    
    # Let's plot for Junction 1 specifically as it has the highest traffic
    j1_val = val_plot_df[val_plot_df['Junction'] == 1].head(168) # 1 week (168 hours)
    
    plt.plot(j1_val['DateTime'], j1_val['Vehicles'], label='Actual Vehicles', color='blue', alpha=0.7)
    plt.plot(j1_val['DateTime'], j1_val['Predictions'], label='XGBoost Predicted', color='red', linestyle='--', alpha=0.9)
    plt.title("Junction 1: Actual vs. XGBoost Predicted Traffic Volume (1-Week Validation Sample)")
    plt.xlabel("Date & Time")
    plt.ylabel("Vehicle Count")
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("traffic_forecasting_eval.png")
    print("      Saved 'traffic_forecasting_eval.png'")
    
    print("[5/6] Retraining model on full dataset for final predictions...")
    full_model = xgb.XGBRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=6,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )
    
    X_full = train_df[features]
    y_full = train_df[target]
    full_model.fit(X_full, y_full)
    
    # Save full model
    model_save_path = "traffic_model.json"
    full_model.save_model(model_save_path)
    print(f"      Saved model to '{model_save_path}'")
    
    print("[6/6] Generating forecasting predictions for test set...")
    X_test = test_df[features]
    test_preds = full_model.predict(X_test)
    
    # Bound predictions to be non-negative
    test_preds = np.clip(test_preds, 0, None)
    
    # Create final prediction output dataframe
    test_df['Vehicles'] = test_preds.astype(int)
    prediction_output = test_df[['ID', 'Vehicles']]
    
    prediction_file = "traffic_predictions.csv"
    prediction_output.to_csv(prediction_file, index=False)
    print(f"      Saved forecasts to '{prediction_file}'")
    print("      Verification: first 5 predictions:")
    print(prediction_output.head())
    print("Traffic forecasting model training and prediction complete!")

if __name__ == "__main__":
    main()
