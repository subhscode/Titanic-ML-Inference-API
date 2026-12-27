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

# Day 6 – Real-Time ML Inference REST API & Capstone

## Project Overview
Converted the trained Titanic Machine Learning model into a REST API using FastAPI and deployed it using Docker.

## Tasks Implemented
- FastAPI application development
- ML model loading using Joblib
- REST API endpoint for predictions
- Input validation using Pydantic
- Survival and death probability prediction
- API testing using Pytest
- Docker image creation
- Docker container deployment
- API testing through Swagger UI

## API Endpoint
POST /predict

## Technologies Used
- Python
- Pandas
- Scikit-Learn
- FastAPI
- Pydantic
- Pytest
- Docker

## Docker
Image: titanic-ml-api
Container: titanic-api

## API Documentation
http://127.0.0.1:8000/docs