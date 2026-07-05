import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Target file configuration
data_file_name = "traffic.csv" 

if not os.path.exists(data_file_name):
    print(f"❌ Error: Could not find '{data_file_name}' in this folder. Check the name!")
else:
    # 2. Reading the dataset
    print("🔄 Loading smart city traffic dataset...")
    df = pd.read_csv(data_file_name)
    
    # 3. Viewing the structure
    print("\n--- FIRST 5 ROWS ---")
    print(df.head())
    print("\n--- COLUMN DATA TYPES ---")
    print(df.info())
    
    # 4. Convert date string to an active DateTime object
    print("\n⏰ Parsing string timestamps into DateTime objects...")
    df['DateTime'] = pd.to_datetime(df['DateTime'])
    
    # 5. Extract essential time features for forecasting peaks
    df['hour'] = df['DateTime'].dt.hour
    df['day_of_week'] = df['DateTime'].dt.dayofweek
    df['month'] = df['DateTime'].dt.month
    
    # 6. Flag special calendar events (Crucial for the problem statement)
    # This maps key 2017 public holidays impacting regular patterns
    holiday_dates = ['2017-01-01', '2017-01-26', '2017-05-01', '2017-08-15', '2017-10-02', '2017-12-25']
    df['is_holiday'] = df['DateTime'].dt.strftime('%Y-%m-%d').isin(holiday_dates).astype(int)
    print("✅ Feature engineering complete! Added: hour, day_of_week, month, is_holiday.")
    
    # 7. Create a visual trend analysis chart
    print("\n📊 Generating visualization for the four junctions...")
    plt.figure(figsize=(12, 6))
    
    # We take the first 400 snapshot rows to observe weekly variations neatly
    sns.lineplot(data=df.head(400), x='DateTime', y='Vehicles', hue='Junction', palette='Set2')
    
    plt.title("Smart City Traffic Volume Variations Across Junctions")
    plt.xlabel("Date & Time")
    plt.ylabel("Vehicle Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    
  
    plot_output_name = "junction_traffic_trends.png"
    plt.savefig(plot_output_name)
    print(f"💾 Plot successfully saved as '{plot_output_name}' inside this directory!")
    # plt.show()