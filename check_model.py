import joblib

model = joblib.load("model/customer_churn_model.joblib")


preprocessor = model.named_steps["preprocessing"]

preprocessor = model.named_steps["preprocessing"]

for name, transformer, columns in preprocessor.transformers_:
    if name == "num_cols":
        print("Numerical columns:", columns)