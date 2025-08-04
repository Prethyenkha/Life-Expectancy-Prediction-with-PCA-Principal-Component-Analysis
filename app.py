from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load saved model, PCA, and scaler
model = joblib.load("pca_rf_model.joblib")
pca = joblib.load("pca_transformer.joblib")
scaler = joblib.load("scaler.joblib")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        female = float(request.form['female'])
        both = float(request.form['both'])
        male = float(request.form['male'])

        # Prepare and transform input
        features = np.array([[female, both, male]])
        scaled_features = scaler.transform(features)
        pca_features = pca.transform(scaled_features)

        # Make prediction
        prediction = model.predict(pca_features)[0]
        result = "High Life Expectancy" if prediction == 1 else "Low Life Expectancy"

        return render_template('index.html', prediction_text=f"Prediction: {result}")

if __name__ == "__main__":
    app.run(debug=True)
