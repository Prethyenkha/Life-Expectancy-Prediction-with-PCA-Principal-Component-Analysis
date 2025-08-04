# Life Expectancy Predictor

This project is a web application that predicts life expectancy using a machine learning model with PCA (Principal Component Analysis) and a Random Forest classifier. The app is built with Flask and uses pre-trained models and transformers.

## Project Structure

- `app.py` — Flask web application.
- `life_expectancy.csv` — Dataset used for training.
- `model.ipynb` — Jupyter notebook for data processing, model training, and exporting.
- `pca_rf_model.joblib` — Trained Random Forest model.
- `pca_transformer.joblib` — Trained PCA transformer.
- `scaler.joblib` — Trained data scaler.
- `requirements.txt` — Python dependencies.
- `static/style.css` — CSS styles for the web app.
- `templates/index.html` — HTML template for the web app.

## Setup Instructions

1. **Install dependencies**

   ```sh
   pip install -r requirements.txt
   ```

2. **Run the application**

   ```sh
   python app.py
   ```

3. **Access the app**

   Open your browser and go to [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Usage

- Enter the required life expectancy values for Female, Both Sexes, and Male.
- Click "Predict" to get the prediction result.

## Model Training

Model training and export are performed in [`model.ipynb`](model.ipynb). The notebook covers:
- Data loading and preprocessing
- Scaling and PCA transformation
- Model training with Random Forest
- Saving the model, PCA, and scaler with joblib

## License

This project is for educational purposes.