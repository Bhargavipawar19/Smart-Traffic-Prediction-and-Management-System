# Smart Traffic Prediction and Management System

An AI/ML-based application designed to predict traffic volume, classify congestion levels, and support smarter traffic management through data-driven insights.

## Project Overview

The Smart Traffic Prediction and Management System uses Machine Learning techniques to analyze historical traffic data and predict traffic conditions.

The project provides an interactive web dashboard built using Streamlit, allowing users to explore traffic patterns, view predictions, and understand congestion levels.

## Key Features

- Traffic volume prediction
- Traffic congestion classification
- Historical traffic data analysis
- Interactive data visualizations
- Weather-related traffic analysis
- Traffic management recommendations
- User-friendly Streamlit dashboard

## Machine Learning Models

The project uses:

1. **Random Forest Regression** – To predict traffic volume.
2. **Random Forest Classification** – To classify traffic congestion levels.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Joblib
- Jupyter Notebook

## Project Structure

```text
Smart-Traffic-Prediction-and-Management-System/
│
├── app.py
├── TrafficVolumePrediction.ipynb
├── Train.csv
├── requirements.txt
├── README.md
├── .gitignore
│
└── models/
    └── smart_traffic_models.pkl
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Bhargavipawar19/Smart-Traffic-Prediction-and-Management-System.git
```

### 2. Open the project folder

```bash
cd Smart-Traffic-Prediction-and-Management-System
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

## Project Objectives

- Predict traffic volume using Machine Learning.
- Identify different traffic congestion levels.
- Analyze historical traffic patterns.
- Explore the relationship between weather and traffic.
- Support intelligent traffic management decisions.

## Author

**Bhargavi Pawar**

Computer Engineering | AI/ML Project

## Project Purpose

Developed as an academic project to explore the use of Artificial Intelligence and Machine Learning in intelligent traffic prediction and management.