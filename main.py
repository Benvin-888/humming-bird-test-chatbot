from fastapi import FastAPI
from pydantic import BaseModel

from chatbot import Chatbot


app = FastAPI(
    title="Hummingbird AI Prototype",
    description="Prototype chatbot for Hummingbird product data",
    version="1.0.0"
)

bot = Chatbot()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Hummingbird AI Prototype is running! 🐦"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    response = bot.answer(request.message)

    return {
        "message": request.message,
        "response": response
    }