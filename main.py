from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Input schema
class InputData(BaseModel):
    data: str

# Fake model (rule-based)
def simple_model(text):
    if "good" in text.lower():
        return "positive"
    elif "bad" in text.lower():
        return "negative"
    else:
        return "neutral"

# API endpoint
@app.post("/predict")
def predict(input_data: InputData):
    result = simple_model(input_data.data)
    return {"prediction": result}