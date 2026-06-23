from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load saved model and scaler
with open("fraud_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Extract inputs from form
        data = []
        for i in range(1, 29):  # V1 to V28
            data.append(float(request.form.get(f'V{i}')))

        time_val = float(request.form.get('Time'))
        amount_val = float(request.form.get('Amount'))

        # Scale Time and Amount
        scaled_vals = scaler.transform([[time_val, amount_val]])[0]
        time_scaled = scaled_vals[0]
        amount_scaled = scaled_vals[1]

        final_input = np.array([time_scaled, amount_scaled] + data).reshape(1, -1)
        prediction = model.predict(final_input)[0]

        result = "Fraudulent Transaction" if prediction == 1 else "Legitimate Transaction"
        return render_template('result.html', prediction=result)

    except Exception as e:
        return str(e)

if __name__ == '__main__':
    app.run(debug=True)