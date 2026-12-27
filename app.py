
from flask import Flask, render_template, request
import pandas as pd
import pickle
import os

app = Flask(__name__)

# Features used during model training
FEATURES = [
    'Gender',
    'age',
    'education',
    'currentSmoker',
    'cigsPerDay',
    'BPMeds',
    'prevalentStroke',
    'prevalentHyp',
    'diabetes',
    'totChol',
    'sysBP',
    'diaBP',
    'BMI',
    'heartRate',
    'glucose'
]

# Load trained model
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    'Logistic_Regression_Model.pkl'
)

try:
    with open(MODEL_PATH, 'rb') as file:
        model = pickle.load(file)

    print("Model loaded successfully!")

except Exception as e:
    model = None
    print("Error loading model:", e)


# Home page
@app.route('/')
def home():
    return render_template(
        'index.html',
        prediction=None,
        no_probability=None,
        yes_probability=None,
        error=None
    )


# Prediction page
@app.route('/predict', methods=['POST'])
def predict():

    if model is None:
        return render_template(
            'index.html',
            prediction=None,
            no_probability=None,
            yes_probability=None,
            error="Model could not be loaded. Check the model file."
        )

    try:
        # Get values from HTML form
        input_values = []

        for feature in FEATURES:
            value = request.form.get(feature)

            if value is None or value.strip() == '':
                raise ValueError(
                    f"Please select a value for {feature}."
                )

            input_values.append(float(value))

        # Convert input into DataFrame
        input_df = pd.DataFrame(
            [input_values],
            columns=FEATURES
        )

        # Predict result
        result = int(model.predict(input_df)[0])

        # Calculate prediction probabilities
        probabilities = model.predict_proba(input_df)[0]

        classes = list(model.classes_)

        no_probability = round(
            float(probabilities[classes.index(0)]) * 100, 2
        )

        yes_probability = round(
            float(probabilities[classes.index(1)]) * 100, 2
        )

        # Display prediction
        if result == 0:
            prediction = "No Heart Stroke Risk Predicted"
        else:
            prediction = "Heart Stroke Risk Predicted"

        return render_template(
            'index.html',
            prediction=prediction,
            no_probability=no_probability,
            yes_probability=yes_probability,
            error=None
        )

    except Exception as e:
        return render_template(
            'index.html',
            prediction=None,
            no_probability=None,
            yes_probability=None,
            error=str(e)
        )


# Run Flask application
if __name__ == '__main__':
    app.run(debug=True)
