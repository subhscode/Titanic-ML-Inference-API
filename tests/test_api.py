
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

valid_data = {
    "Pclass": 3,
    "Sex": "male",
    "Age": 22,
    "SibSp": 1,
    "Parch": 0,
    "Fare": 7.25,
    "Embarked": "S"
}


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_prediction():
    response = client.post("/predict", json=valid_data)

    assert response.status_code == 200

    result = response.json()

    assert "prediction" in result
    assert "survival_probability" in result
    assert "death_probability" in result

    assert result["prediction"] in [0, 1]

    assert 0 <= result["survival_probability"] <= 1
    assert 0 <= result["death_probability"] <= 1


def test_invalid_input():
    response = client.post("/predict", json={
        "Pclass": 3,
        "Sex": "male"
    })

    assert response.status_code == 422
