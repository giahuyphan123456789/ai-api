from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InputData(BaseModel):
    data: str

def simple_model(text):
    if "good" in text.lower():
        return "positive"
    elif "bad" in text.lower():
        return "negative"
    else:
        return "neutral"

@app.get("/")
def home():
    return {"message": "API is running"}

@app.post("/predict")
def predict(input_data: InputData):
    return {"prediction": simple_model(input_data.data)}