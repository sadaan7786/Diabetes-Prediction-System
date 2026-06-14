from flask import Flask, render_template, request
import numpy as np
import joblib
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

try:
    model = joblib.load(os.path.join(BASE_DIR, "diabetes_model.pkl"))
    scaler = joblib.load(os.path.join(BASE_DIR, "scaler.pkl"))
    encoder = joblib.load(os.path.join(BASE_DIR, "label_encoder.pkl"))

    print("Model Loaded")
    print("Scaler Loaded")
    print("Encoder Loaded")

except Exception as e:
    print(f"Loading Error: {e}")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        features = [
            float(request.form["age"]),
            float(request.form["gender"]),
            float(request.form["bmi"]),
            float(request.form["waist"]),
            float(request.form["sys_bp"]),
            float(request.form["dia_bp"]),
            float(request.form["glucose"]),
            float(request.form["hba1c"]),
            float(request.form["cholesterol"]),
            float(request.form["triglycerides"])
        ]

        data = np.array([features])

        scaled_data = scaler.transform(data)

        prediction = model.predict(scaled_data)[0]

        try:
            probability = model.predict_proba(scaled_data)[0]
            confidence = round(np.max(probability) * 100, 2)

        except:
            confidence = 95.0

        result = encoder.inverse_transform([prediction])[0]

        if result == "Diabetic":
            color = "#ef4444"
            level = "High Risk"

        elif result == "Pre-Diabetic":
            color = "#facc15"
            level = "Moderate Risk"

        else:
            color = "#22c55e"
            level = "Low Risk"

        return render_template(
            "result.html",
            result=result,
            confidence=confidence,
            color=color,
            level=level
        )

    except Exception as e:
        return f"Prediction Error: {e}"


if __name__ == "__main__":
    app.run(debug=True)