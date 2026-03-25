from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="AI Prediction API",
    description="Simple AI inference API using rule-based model",
    version="1.0"
)

# ======================
# MODEL LOGIC
# ======================
def predict_sentiment(text: str) -> str:
    text = text.lower()
    if "good" in text:
        return "positive"
    elif "bad" in text:
        return "negative"
    return "neutral"


# ======================
# REQUEST SCHEMA
# ======================
class InputData(BaseModel):
    data: str


# ======================
# ROUTES
# ======================

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head>
            <title>AI API Demo</title>
        </head>
        <body style="font-family: Arial; text-align: center; margin-top: 50px;">
            <h1>🚀 AI Prediction API</h1>
            <p>Nhập text để dự đoán sentiment</p>

            <input id="inputText" type="text" placeholder="Type something..." style="padding:10px; width:300px;">
            <br><br>

            <button onclick="predict()" style="padding:10px 20px;">Predict</button>

            <h2 id="result"></h2>

            <script>
                async function predict() {
                    let text = document.getElementById("inputText").value;

                    let response = await fetch('/predict', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({data: text})
                    });

                    let data = await response.json();
                    document.getElementById("result").innerText = "Result: " + data.prediction;
                }
            </script>
        </body>
    </html>
    """


@app.post("/predict")
def predict(input_data: InputData):
    result = predict_sentiment(input_data.data)
    return {"prediction": result}