from fastapi import FastAPI
from pydantic import BaseModel
from models.predict import predict_ticket

app = FastAPI()


class TicketRequest(BaseModel):
    text: str


@app.get("/")
def home():
    return {"message": "Customer Support AI is running"}


@app.post("/predict")
def predict(request: TicketRequest):
    result = predict_ticket(request.text)
    return {"prediction": result}