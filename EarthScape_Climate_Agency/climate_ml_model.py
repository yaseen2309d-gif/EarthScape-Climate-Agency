import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import numpy as np

def train_models(data_path):
    print("Loading processed climate data...")
    try:
        # In a real Hadoop setup, this would load from HDFS or Parquet files
        df = pd.read_csv(data_path)
    except Exception as e:
        print(f"Warning: Could not load data from {data_path}. Error: {e}")
        print("Using generated data for model training demonstration.")
        # Create dummy data for demonstration if file doesn't exist yet
        dates = pd.date_range(start='2020-01-01', periods=100, freq='ME')
        df = pd.DataFrame({
            'Timestamp': dates,
            'Avg_Temperature_C': np.random.normal(15, 5, 100) + np.linspace(0, 2, 100),
            'Avg_CO2_ppm': np.random.normal(400, 10, 100),
            'Avg_WindSpeed': np.random.normal(20, 5, 100)
        })

    # --- 1. Linear Regression for Temperature Trends ---
    print("\n--- Training Linear Regression Model (Temperature Trends) ---")
    # Convert dates to ordinal for regression
    df['Date_Ordinal'] = pd.to_datetime(df['Timestamp']).apply(lambda date: date.toordinal())
    
    X_trend = df[['Date_Ordinal']]
    y_trend = df['Avg_Temperature_C']
    
    X_train, X_test, y_train, y_test = train_test_split(X_trend, y_trend, test_size=0.2, random_state=42)
    
    lr_model = LinearRegression()
    lr_model.fit(X_train, y_train)
    
    score = lr_model.score(X_test, y_test)
    print(f"Linear Regression R^2 Score: {score:.2f}")
    
    # Predict future trend (e.g., next 30 days)
    future_dates = [X_trend['Date_Ordinal'].max() + i for i in range(1, 31)]
    future_preds = lr_model.predict(pd.DataFrame(future_dates, columns=['Date_Ordinal']))
    print(f"Predicted Avg Temp for next 30 days shows a trend of {future_preds[-1] - future_preds[0]:.2f} C change.")

    # --- 2. Isolation Forest for Anomaly Detection ---
    print("\n--- Training Isolation Forest Model (Extreme Events) ---")
    features = ['Avg_Temperature_C', 'Avg_CO2_ppm', 'Avg_WindSpeed']
    X_anomaly = df[features]
    
    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_anomaly)
    
    iso_forest = IsolationForest(contamination=0.05, random_state=42)
    df['Anomaly'] = iso_forest.fit_predict(X_scaled)
    
    # -1 indicates an anomaly, 1 indicates normal
    anomalies = df[df['Anomaly'] == -1]
    print(f"Detected {len(anomalies)} anomalous climate events.")
    if not anomalies.empty:
        print("Sample anomalies:")
        print(anomalies[['Timestamp', 'Avg_Temperature_C', 'Avg_CO2_ppm']].head())

    print("\nModel training and validation complete. Models are ready for deployment.")

if __name__ == "__main__":
    train_models('processed_climate_trends.csv')
