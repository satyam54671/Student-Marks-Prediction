from flask import Flask, render_template, request, jsonify
import numpy as np
import pandas as pd
import joblib
import os
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import seaborn as sns
import io
import base64

app = Flask(__name__)

# Load or train the model
def load_or_train_model():
    model_path = "Student_mark_prediction_model.pkl"
    if os.path.exists(model_path):
        return joblib.load(model_path)
    else:
        # Load and prepare data
        df = pd.read_csv("student_info.csv")
        df2 = df.fillna(df.mean())
        
        X = df2.drop("student_marks", axis="columns")
        y = df2.drop("study_hours", axis="columns")
        
        # Train model
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=51)
        lr = LinearRegression()
        lr.fit(X_train, y_train)
        
        # Save model
        joblib.dump(lr, model_path)
        return lr

# Load model
model = load_or_train_model()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get study hours from request
        study_hours = float(request.json['study_hours'])
        
        # Validate input
        if study_hours < 0 or study_hours > 24:
            return jsonify({'error': 'Study hours must be between 0 and 24'}), 400
        
        # Make prediction
        prediction = model.predict([[study_hours]])[0][0]
        
        # Ensure prediction is within reasonable bounds (0-100)
        prediction = max(0, min(100, prediction))
        
        return jsonify({
            'study_hours': study_hours,
            'predicted_marks': round(prediction, 2),
            'message': f'For {study_hours} hours of study, predicted marks: {round(prediction, 2)}%'
        })
    
    except ValueError:
        return jsonify({'error': 'Please enter a valid number for study hours'}), 400
    except Exception as e:
        return jsonify({'error': 'An error occurred while making prediction'}), 500

@app.route('/statistics')
def get_statistics():
    try:
        df = pd.read_csv("student_info.csv")
        df2 = df.fillna(df.mean())
        
        stats = {
            'total_students': len(df2),
            'avg_study_hours': round(df2['study_hours'].mean(), 2),
            'avg_marks': round(df2['student_marks'].mean(), 2),
            'max_study_hours': round(df2['study_hours'].max(), 2),
            'min_study_hours': round(df2['study_hours'].min(), 2),
            'max_marks': round(df2['student_marks'].max(), 2),
            'min_marks': round(df2['student_marks'].min(), 2),
            'correlation': round(df2['study_hours'].corr(df2['student_marks']), 3)
        }
        
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': 'Error loading statistics'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
