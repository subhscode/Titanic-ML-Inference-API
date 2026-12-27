
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

# Load trained champion model
model = joblib.load("best_model.joblib")

# Create FastAPI application
app = FastAPI(
    title="Titanic Survival Prediction API",
    description="ML API for predicting Titanic passenger survival",
    version="1.0.0"
)

# Input data schema
class Passenger(BaseModel):
    Pclass: int
    Sex: str
    Age: float
    SibSp: int
    Parch: int
    Fare: float
    Embarked: str


@app.get("/")
def home():
    return {"message": "Titanic ML API is running"}


@app.post("/predict")
def predict(passenger: Passenger):
    data = pd.DataFrame([passenger.model_dump()])

    prediction = int(model.predict(data)[0])
    probabilities = model.predict_proba(data)[0]

    return {
        "prediction": prediction,
        "survival_probability": float(probabilities[1]),
        "death_probability": float(probabilities[0])
    }
