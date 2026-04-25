import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

def main():
    print("Loading dataset...")
    df = pd.read_csv("dataset.csv")
    
    # We drop 'day' from features because it's just an index
    features = ['wakeup', 'steps', 'meals', 'sleep']
    X = df[features]
    
    # Initialize the Isolation Forest model
    # contamination defines the proportion of outliers in the data
    print("Training Isolation Forest model...")
    model = IsolationForest(contamination=0.1, random_state=42)
    model.fit(X)
    
    # Save the model
    joblib.dump(model, "anomaly_model.pkl")
    print("Model saved as anomaly_model.pkl")
    
    # Calculate average routines using only normal days for explanation logic
    df['anomaly'] = model.predict(X)
    normal_data = df[df['anomaly'] == 1]
    
    averages = {
        'wakeup': normal_data['wakeup'].mean(),
        'steps': normal_data['steps'].mean(),
        'meals': normal_data['meals'].mean(),
        'sleep': normal_data['sleep'].mean()
    }
    
    joblib.dump(averages, "routine_averages.pkl")
    print("Routine averages saved as routine_averages.pkl")

if __name__ == "__main__":
    main()
