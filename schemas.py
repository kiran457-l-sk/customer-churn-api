from typing import Annotated, Literal, Optional
from pydantic import BaseModel, Field, field_validator,ConfigDict


class CustomerData(BaseModel):
    model_config = ConfigDict(
    json_schema_extra={
        "examples": [
            {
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
        ]
    }
)
    gender: Annotated[Literal[0,1], Field(description="Customer gender")]
    SeniorCitizen: Annotated[Literal[0, 1], Field(description="Senior Citizen status: 0 or 1")]
    Partner: Annotated[Literal[0,1], Field(description="Whether customer has a partner")]
    Dependents: Annotated[Literal[0,1], Field(description="Whether customer has dependents")]
    tenure: Annotated[int, Field(description="Number of months the customer has stayed", ge=0)]
    PhoneService: Annotated[Literal[0,1], Field(description="Whether customer has phone service")]
    MultipleLines: Annotated[
        Literal[0,1],
        Field(description="Whether customer has multiple phone lines"),
    ]
    InternetService: Annotated[
        Literal["DSL","Fiber optic","No"],
        Field(description="Customer internet service type"),
    ]
    OnlineSecurity: Annotated[
        Literal[0,1],
        Field(description="Whether customer has online security"),
    ]
    OnlineBackup: Annotated[
        Literal[0,1],
        Field(description="Whether customer has online backup"),
    ]
    DeviceProtection: Annotated[
        Literal[0,1],
        Field(description="Whether customer has device protection"),
    ]
    TechSupport: Annotated[
        Literal[0,1],
        Field(description="Whether customer has technical support"),
    ]
    StreamingTV: Annotated[
        Literal[0,1],
        Field(description="Whether customer has streaming TV"),
    ]
    StreamingMovies: Annotated[
        Literal[0,1],
        Field(description="Whether customer has streaming movies"),
    ]
    Contract: Annotated[
        Literal["Month-to-month","One year","Two year"],
        Field(description="Customer contract type"),
    ]
    PaperlessBilling: Annotated[
        Literal[0,1],
        Field(description="Whether customer uses paperless billing"),
    ]
    PaymentMethod: Annotated[
        Literal[
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)",
        ],
        Field(description="Customer payment method"),
    ]

    TotalCharges: Annotated[
        float,
        Field(description="Total charges paid by customer", ge=0),
    ]

class PredictionResponse(BaseModel):
    prediction:int
    churn_status:str
    no_churn_probability:float
    churn_probability:float

    
                             

