**CardioCare – Heart Stroke Risk Prediction README** 

## **1. Project Overview**

This section introduces your project.

It explains that CardioCare is a web application that uses Machine Learning to predict the risk of heart stroke based on a patient's health information.

**In simple words:**

A user enters health details such as age, blood pressure, cholesterol and glucose levels. The application uses a trained Logistic Regression model to generate a prediction.

## **2. Project Objective**

This explains why you developed the project.

Your objective is to demonstrate how Machine Learning can analyze health information and help create awareness about potential heart-stroke risks.

## **3. Features**

This section lists what your application can do.

| Feature                   | Explanation                         |
| ------------------------- | ----------------------------------- |
| User-friendly interface   | Easy-to-use website                 |
| Patient information form  | Collects health details             |
| Risk prediction           | Predicts the model's classification |
| Logistic Regression       | Machine Learning algorithm          |
| Probability visualization | Displays prediction percentages     |
| Clear form                | Allows users to reset inputs        |

## **4. Technologies Used**

This section tells visitors which technologies you used.

| Technology          | Purpose                                 |
| ------------------- | --------------------------------------- |
| Python              | Main programming language               |
| Flask               | Connects frontend and backend           |
| HTML                | Creates webpage structure               |
| CSS                 | Designs the webpage                     |
| Logistic Regression | Predicts the classification             |
| Scikit-learn        | Provides Machine Learning functionality |
| NumPy               | Numerical operations                    |
| Pandas              | Data manipulation                       |
| Joblib              | Helps load the saved model              |
| Gunicorn            | Runs the application in deployment      |

## **5. Input Parameters**

Your model uses 15 input features.

Let's understand them:

1. **Gender:** Male or female.
2. **Age:** Patient's age.
3. **Education:** Education level.
4. **Current Smoker:** Whether the patient currently smokes.
5. **Cigarettes Per Day:** Number of cigarettes smoked daily.
6. **Blood Pressure Medication:** Whether the patient takes BP medication.
7. **Prevalent Stroke:** Previous history of stroke.
8. **Prevalent Hypertension:** Whether the patient has hypertension.
9. **Diabetes:** Whether the patient has diabetes.
10. **Total Cholesterol:** Cholesterol level.
11. **Systolic Blood Pressure:** Upper blood pressure reading.
12. **Diastolic Blood Pressure:** Lower blood pressure reading.
13. **BMI:** Body Mass Index.
14. **Heart Rate:** Number of heartbeats per minute.
15. **Glucose Level:** Blood glucose level.

These values are given to the trained model to generate a prediction.

## **6. Machine Learning Algorithm**

[Logistic Regression: Complete Guide with Mathematical Foundations & Python Implementation - Interactive | Michael Brenndoerfer | Michael Brenndoerfer](https://images.openai.com/static-rsc-4/8D9v-pfI9pWqWsgn_p0cacAgq4pqQnmfsFGiVCOFN2lpTF0gb75qMMoJD99JotQmSZO17c108MuyZevDKmf-5RFKJ0zNjlmIejngBPhkr9ss6R4LG5VLR9MGaruR1L-SSVDtctGloE-xnhiFO7gRi0doWPCU1xTwo4UIfKI-ILI?purpose=inline)

**Logistic Regression**

Logistic Regression is a supervised Machine Learning algorithm mainly used for classification problems.

In your project, it performs binary classification.

- Class 0: Negative prediction.
- Class 1: Positive prediction.

The model also provides probability estimates for both classes.

For example, a hypothetical prediction might show:

- No heart stroke: 80%
- Heart stroke: 20%

These are model estimates, not a medical diagnosis. Confirm the class mapping against your model training code.

## **7. Project Structure**

This section explains the purpose of each file in your GitHub repository.

```plaintext
CardioCare/
│
├── app.py
├── index.html
├── Logistic_Regression_Model.pkl
├── requirements.txt
├── Procfile
└── README.md
```

| File                          | Purpose                        |
| ----------------------------- | ------------------------------ |
| app.py                        | Handles backend operations     |
| index.html                    | Displays the website           |
| Logistic_Regression_Model.pkl | Stores the trained ML model    |
| requirements.txt              | Lists required Python packages |
| Procfile                      | Deployment configuration       |
| README.md                     | Explains the project           |

**Important:** Your uploaded files did not include `app.py`. You need to add it for the application to run.

## **8. Installation and Setup**

This section teaches other developers how to run your project.

There are six steps:

- Step 1: Clone downloads your GitHub repository to your computer.
- Step 2: Navigate enters the project folder.
- Step 3: Create a virtual environment to isolate project dependencies.
- Step 4: Install dependencies downloads the required Python libraries.
- Step 5: Run the application starts your Flask backend.
- Step 6: Open in browser displays your application.

For example:

```bash
pip install -r requirements.txt
python app.py
```

Then open:

`http://127.0.0.1:5000/`

## **9. How the Application Works**

This explains the complete workflow of your project.

**User enters patient health information**

**Flask receives the information**

**Logistic Regression model processes the inputs**

**Prediction and probabilities are generated**

**Result is displayed on the website**

## **10. Deployment**

This section explains how your application can be hosted online.

Your Procfile contains:

```plaintext
web: gunicorn app:app
```

Explanation:

- `web`: Identifies the web process.
- `gunicorn`: Production application server.
- `app:app`: Refers to the Flask application object named `app` inside `app.py`.

