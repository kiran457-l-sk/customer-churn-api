from fastapi.testclient import TestClient
from main import app

client=TestClient(app)

def test_home():
    response=client.get("/")

    assert response.status_code==200
    assert response.json()=={"Message":"Churn Prediction API"}

def test_health():
    response=client.get("/health")

    assert response.status_code==200
    assert response.json()=={"status":"healthy"}

def test_predict():
    customer_data = {
        "gender": 1,
        "SeniorCitizen": 0,
        "Partner": 1,
        "Dependents": 0,
        "tenure": 12,
        "PhoneService": 1,
        "MultipleLines": 0,
        "InternetService": "Fiber optic",
        "OnlineSecurity": 0,
        "OnlineBackup": 1,
        "DeviceProtection": 0,
        "TechSupport": 0,
        "StreamingTV": 1,
        "StreamingMovies": 1,
        "Contract": "Month-to-month",
        "PaperlessBilling": 1,
        "PaymentMethod": "Electronic check",
        "TotalCharges": 906.0
    }

    response=client.post("/predict",json=customer_data)
    assert response.status_code==200
    result=response.json()

    assert result["prediction"] in [0,1]
    assert result["churn_status"] in ["Yes","No"]
    assert 0<=result["no_churn_probability"] <=1
    assert 0<=result["churn_probability"] <=1
    assert abs(
        result["no_churn_probability"] + result["churn_probability"] -1
    ) <0.001


def test_predict_invalid_input():
    customer_data = {
        "gender": 1,
        "SeniorCitizen": 0,
        "Partner": 1,
        "Dependents": 0,
        "tenure": -5,
        "PhoneService": 1,
        "MultipleLines": 0,
        "InternetService": "Fiber optic",
        "OnlineSecurity": 0,
        "OnlineBackup": 1,
        "DeviceProtection": 0,
        "TechSupport": 0,
        "StreamingTV": 1,
        "StreamingMovies": 1,
        "Contract": "Month-to-month",
        "PaperlessBilling": 1,
        "PaymentMethod": "Electronic check",
        "TotalCharges": 906.0
    }

    response=client.post("/predict",json=customer_data)

    assert response.status_code==422

    
def test_predict_invalid_category():
    customer_data = {
        "gender": 1,
        "SeniorCitizen": 0,
        "Partner": 1,
        "Dependents": 0,
        "tenure": 5,
        "PhoneService": 1,
        "MultipleLines": 0,
        "InternetService": "Satellite",
        "OnlineSecurity": 0,
        "OnlineBackup": 1,
        "DeviceProtection": 0,
        "TechSupport": 0,
        "StreamingTV": 1,
        "StreamingMovies": 1,
        "Contract": "Month-to-month",
        "PaperlessBilling": 1,
        "PaymentMethod": "Electronic check",
        "TotalCharges": 906.0
    }
    response=client.post("/predict",json=customer_data)
    assert response.status_code==422