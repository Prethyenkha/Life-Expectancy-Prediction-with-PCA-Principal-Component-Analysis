# 🌍 Life Expectancy Predictor

A web application that predicts life expectancy using a machine learning model with **PCA (Principal Component Analysis)** and a **Random Forest** classifier. Built with Flask and powered by pre-trained models and transformers.

---

## 🚀 Features

- Predicts life expectancy using gender-specific inputs.
- Utilizes PCA for dimensionality reduction and Random Forest for classification.
- Interactive and responsive web interface built with Flask.
- Scalable and reproducible model pipeline using `joblib`.

---

## 📁 Project Structure

```
.
├── app.py                   # Flask web application
├── life_expectancy.csv      # Dataset used for training
├── model.ipynb              # Jupyter notebook for data processing and training
├── pca_rf_model.joblib      # Trained Random Forest model
├── pca_transformer.joblib   # Trained PCA transformer
├── scaler.joblib            # Trained data scaler
├── requirements.txt         # Project dependencies
├── static/
│   └── style.css            # Web styling
└── templates/
    └── index.html           # HTML UI template
```

---

## ⚙️ Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

### 3. Open in Browser

Navigate to:

```
http://127.0.0.1:5000/
```

---

## 🧠 Model Training Workflow

Model training and export are handled in [`model.ipynb`](model.ipynb), which includes:

- Data loading and cleaning
- Feature scaling using `StandardScaler`
- Dimensionality reduction via PCA
- Model training using `RandomForestClassifier`
- Saving pipeline components using `joblib`

---

## 🧪 Usage

1. Enter the required life expectancy values:
   - Female
   - Both Sexes
   - Male
2. Click **Predict**.
3. The predicted life expectancy category will be displayed.

---

## 📦 Dependencies

Key packages include:

- Flask
- Pandas
- Scikit-learn
- Joblib
- Jupyter

---

## 🖼️ App Preview

<img width="1347" height="628" alt="Screenshot 2025-08-05 152219" src="https://github.com/user-attachments/assets/86b19566-a690-448d-bfad-6db7c07d51a5" />

