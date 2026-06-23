# Credit Card Fraud Detection Web App

A web application for detecting fraudulent credit card transactions using machine learning (XGBoost). This project allows users to input transaction details and get predictions whether the transaction is **legitimate** or **fraudulent**.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Dataset](#dataset)
- [Model Training](#model-training)
- [Web App Structure](#web-app-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Author](#author)

---

## Project Overview

This project uses a credit card transactions dataset to train a machine learning model (XGBoost) for fraud detection. The model considers 28 anonymized features (`V1` to `V28`), as well as `Time` and `Amount` of transactions.

The web application is built using **Flask**, allowing users to enter transaction details and get predictions in real-time.

---

## Dataset

- **Source:** [Credit Card Fraud Detection dataset](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- **Size:** 284,807 transactions
- **Features:**
  - `Time` – Seconds elapsed between the transaction and the first transaction in the dataset
  - `V1` – `V28` – Anonymized features obtained from PCA
  - `Amount` – Transaction amount
  - `Class` – Target variable (0 = Legitimate, 1 = Fraudulent)

The dataset is highly imbalanced with very few fraudulent transactions.

---

## Model Training

1. **Preprocessing:**
   - Standardize `Time` and `Amount` using `StandardScaler`.
   - Split the dataset into train and test sets (80%-20%).

2. **Model:**
   - **XGBoost Classifier** with `scale_pos_weight` to handle class imbalance.
   - Trained on the processed features.

3. **Evaluation:**
   - Accuracy, Confusion Matrix, and Classification Report printed.
   - Model saved as `fraud_model.pkl` and scaler as `scaler.pkl` using `pickle`.

---

## Web App Structure

```
project/
│
├─ app.py                 # Flask application
├─ templates/
│   ├─ index.html         # Input form for transactions
│   └─ result.html        # Prediction result page
├─ fraud_model.pkl        # Trained XGBoost model
├─ scaler.pkl             # Scaler for 'Time' and 'Amount'
└─ README.md
```

- `app.py` loads the trained model and scaler, takes user inputs, scales necessary fields, and predicts fraud.
- `templates/` contains HTML templates for user interface.

---

## Installation

1. **Clone the repository:**

```
git clone <repository_url>
cd project
```

2. **Create a virtual environment:**

```
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. **Install dependencies:**

```
pip install -r requirements.txt
```

**Dependencies include:**
- Flask
- pandas
- numpy
- scikit-learn
- xgboost
- matplotlib
- seaborn

---

## Usage

1. Run the Flask app:

```
python app.py
```

2. Open your web browser and go to:

```
http://127.0.0.1:5000/
```

3. Enter the transaction details (`Time`, `Amount`, `V1` to `V28`) and click **Predict**.

4. The app will display either:
   - **Legitimate Transaction**
   - **Fraudulent Transaction**

---


