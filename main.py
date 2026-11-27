from fastapi import FastAPI,HTTPException
app=FastAPI()
from pathlib import Path
import pandas as pd
import joblib
from schemas import PredictionResponse,CustomerData
import logging
logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)


MODEL_PATH=Path("model/customer_churn_model.joblib")
model=joblib.load(MODEL_PATH)

@app.get("/")
def home():
    return{"Message":"Churn Prediction API"}

@app.get("/health")
def health_check():
    return {"status":"healthy"}


@app.post("/predict",response_model=PredictionResponse,status_code=200)
def predict_customer(data:CustomerData):
    try:
        customer_dict=data.model_dump()
        df=pd.DataFrame([customer_dict])
        prediction=model.predict(df)
        result=int(prediction[0])
        probabilities=model.predict_proba(df)
        no_churn_probability=float(probabilities[0][0])
        churn_probability=float(probabilities[0][1])
        return{
            "prediction":result,
            "churn_status":"Yes" if result ==1 else "No",
            "no_churn_probability":round(no_churn_probability,4),
            "churn_probability":round(churn_probability,4)

        }
    except Exception as e:
        logger.exception("Production failed")
        raise HTTPException(
            status_code=500,
            detail="Prediction Failed"
        ) from e
