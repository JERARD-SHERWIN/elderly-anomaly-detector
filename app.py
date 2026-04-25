from flask import Flask, request, jsonify, render_template
import os
from anomaly_detection import detect_anomaly

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    if not os.path.exists("anomaly_model.pkl"):
        return jsonify({"status": "Error", "reasons": ["Model not found! Please run `python train_model.py` first."], "averages": {}}), 500

    data = request.json
    try:
        wakeup = float(data.get('wakeup'))
        steps = int(data.get('steps'))
        meals = int(data.get('meals'))
        sleep = float(data.get('sleep'))
    except ValueError:
        return jsonify({"status": "Error", "reasons": ["Invalid input formatting."], "averages": {}}), 400

    status, reasons, averages = detect_anomaly(wakeup, steps, meals, sleep)
    
    return jsonify({
        "status": status,
        "reasons": reasons,
        "averages": averages,
        "inputs": {
            "wakeup": wakeup,
            "steps": steps,
            "meals": meals,
            "sleep": sleep
        }
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
