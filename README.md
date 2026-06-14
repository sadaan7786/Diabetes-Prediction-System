# Diabetes Prediction System

A machine learning-based web application that predicts an individual's diabetes risk using health indicators from the NHANES (National Health and Nutrition Examination Survey) dataset. The project includes data preprocessing, feature engineering, model training, model evaluation, and deployment through a Flask web interface.

---

## Project Overview

Diabetes is one of the most common chronic diseases worldwide. Early detection can help individuals take preventive measures and seek medical attention before severe complications develop.

This project leverages machine learning techniques to analyze patient health metrics and predict diabetes risk. Multiple classification algorithms were trained and compared, with an ensemble Voting Classifier used to improve predictive performance.

---

## Features

* Data cleaning and preprocessing
* Missing value handling
* Feature engineering and selection
* Class balancing for improved model performance
* Multiple machine learning models

  * Random Forest Classifier
  * Gradient Boosting Classifier
  * AdaBoost Classifier
  * Voting Classifier (Ensemble)
* Model performance evaluation
* Model serialization using Joblib
* Flask-based web application
* Real-time diabetes risk prediction

---

## Tech Stack

### Backend

* Python
* Flask

### Machine Learning

* Scikit-learn

### Data Processing

* Pandas
* NumPy

### Model Persistence

* Joblib

---

## Dataset

### Raw Dataset

**Link:** *https://drive.google.com/file/d/1jEOJp7hMDDxTCfcF95MCC4YE7q1tmUS8/view?usp=drive_link*

### Preprocessed Dataset

**Link:** *https://drive.google.com/file/d/1REdqqnJAuCFdsTx17_UwTl0rX8bYuitn/view?usp=drive_link *

### Dataset Source

The project uses health-related variables extracted from the NHANES dataset for diabetes risk prediction.

---

## Input Features

The model utilizes health indicators such as:

* Age
* Gender
* Body Mass Index (BMI)
* Waist Circumference
* Systolic Blood Pressure
* Diastolic Blood Pressure
* Blood Glucose Level
* Additional health-related measurements from NHANES

---

## Project Structure

```text
Diabetes_Prediction_System/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── encoder.pkl
│
├── templates/
│   ├── index.html
│
├── static/
│   ├── style.css
│
├── notebooks/
│   ├── model_training.ipynb
│
├── data/
│   ├── raw/
│   └── processed/
│
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Diabetes_Prediction_System
```

### 2. Install Required Dependencies

```bash
pip install flask
pip install pandas
pip install numpy
pip install scikit-learn
pip install joblib
```

Or install everything together:

```bash
pip install flask pandas numpy scikit-learn joblib
```

### 3. Run the Application

```bash
python app.py
```

### 4. Open the Web Application

Navigate to:

```text
http://127.0.0.1:5000
```

---

## Machine Learning Pipeline

### 1. Data Collection

NHANES health survey data is collected and prepared for analysis.

### 2. Data Preprocessing

* Handling missing values
* Removing inconsistencies
* Encoding categorical features
* Feature scaling

### 3. Feature Engineering

Relevant health indicators are selected and transformed for model training.

### 4. Model Training

The following models are trained and evaluated:

* Random Forest
* Gradient Boosting
* AdaBoost
* Voting Classifier

### 5. Model Evaluation

Performance metrics such as accuracy, precision, recall, and F1-score are used to compare models.

### 6. Model Saving

The final trained model is saved using Joblib for deployment.

### 7. Deployment

The model is integrated into a Flask web application for real-time predictions.

---

## Dependencies

| Package      | Purpose                                       |
| ------------ | --------------------------------------------- |
| Flask        | Web application framework                     |
| Pandas       | Data manipulation and analysis                |
| NumPy        | Numerical computations                        |
| Scikit-learn | Machine learning algorithms and preprocessing |
| Joblib       | Saving and loading trained models             |

---

## How Prediction Works

1. User enters health information through the web interface.
2. Input data is preprocessed using the same pipeline used during training.
3. The trained machine learning model evaluates the input.
4. Diabetes risk is predicted and displayed to the user.

---

## Future Improvements

* Deep Learning-based prediction models
* Explainable AI (XAI) integration
* REST API support
* Docker containerization
* Cloud deployment
* User authentication and prediction history
* Model retraining pipeline
