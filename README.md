# Day 3 – Feature Engineering & Preprocessing Pipeline

## Project Overview
This project builds a reusable Machine Learning preprocessing pipeline using Scikit-Learn and the Titanic dataset.

## Tasks Implemented
- Dataset loading and inspection
- Missing value imputation
- Numerical feature scaling
- Categorical feature encoding
- Train-test splitting
- ColumnTransformer
- Scikit-Learn Pipeline
- Random Forest classification
- Model evaluation
- Correlation analysis
- Feature importance analysis

## Model Performance
Accuracy: 79.33%

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-Learn

## Notebook
preprocessing_pipeline.ipynb

---

## How to Run the Project Locally

### 1. Clone the Repository

git clone https://github.com/subhscode/Titanic-ML-Inference-API.git

### 2. Navigate to Project Folder

cd Titanic-ML-Inference-API

### 3. Install Dependencies

pip install -r requirements.txt

### 4. Start the API

python -m uvicorn app.main:app --reload

### 5. Open API Documentation

http://127.0.0.1:8000/docs

## Run with Docker

### Build Docker Image

docker build -t titanic-ml-api .

### Start Container

docker run -d -p 8000:8000 --name titanic-api titanic-ml-api

### Access API

http://127.0.0.1:8000/docs

## Example Prediction Input

{
  "Pclass": 3,
  "Sex": "male",
  "Age": 22,
  "SibSp": 1,
  "Parch": 0,
  "Fare": 7.25,
  "Embarked": "S"
}