import joblib
import pandas as pd
import warnings

# Suppress sklearn warnings about feature names
warnings.filterwarnings("ignore", category=UserWarning)

def detect_anomaly(wakeup, steps, meals, sleep):
    """
    Predicts if the day's routine is an anomaly.
    Returns the status and a list of reasons if abnormal.
    """
    try:
        model = joblib.load("anomaly_model.pkl")
        averages = joblib.load("routine_averages.pkl")
    except FileNotFoundError:
        return "Error", ["Model files not found. Please run train_model.py first."], {}

    # Format input for prediction
    input_df = pd.DataFrame(
        [[wakeup, steps, meals, sleep]], 
        columns=['wakeup', 'steps', 'meals', 'sleep']
    )
    
    # Model returns 1 for normal, -1 for anomaly
    prediction = model.predict(input_df)[0]
    
    status = "Normal"
    reasons = []
    
    if prediction == -1:
        status = "Anomaly detected"
        
        # Compare inputs to average normal days to explain *why*
        avg_wakeup = averages['wakeup']
        avg_steps = averages['steps']
        avg_meals = averages['meals']
        
        if wakeup > avg_wakeup + 2.0:
            reasons.append(f"Wake up time very late (Normal: ~{avg_wakeup:.1f})")
        
        if steps < avg_steps * 0.5:
            reasons.append(f"Very low activity ({steps} steps vs Normal: ~{int(avg_steps)})")
            
        if meals < round(avg_meals):
            reasons.append(f"Skipped meals ({meals} meals vs Normal: ~{round(avg_meals)})")
            
        # Fallback reason if nothing specific hit the thresholds
        if len(reasons) == 0:
            reasons.append("General routine significantly deviates from normal patterns")
            
    return status, reasons, averages

if __name__ == "__main__":
    # Test the function
    print("Testing Normal Day (6.5, 1200, 3, 21.5):")
    print(detect_anomaly(6.5, 1200, 3, 21.5))
    print("\nTesting Anomaly Day (9.5, 50, 0, 23.8):")
    print(detect_anomaly(9.5, 50, 0, 23.8))
