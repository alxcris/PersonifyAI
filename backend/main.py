from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import database
import chatbot

# Initialising the server
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Class representation of the package sent to the frontend
class chat_request(BaseModel):
    conversation_id: str
    character_name: str
    user_message: str
    character_description: str


# TODO: class Login_Request(BaseModel)


# FastAPI route for messages.
@app.post("/api/chat")
def chatbot_endpoint(request: chat_request):
    history = database.message_history(request.conversation_id)

    # Send everything from our conversation to GenAI
    chatbot_answer = chatbot.generate_answer(
        character_name = request.character_name,
        character_description = request.character_description,
        user_message = request.user_message,
        conversation_history = history
    )

    # We save the message sent by the User
    database.save_message(request.conversation_id, "user", request.user_message)

    # We save the message sent by the chatbot
    database.save_message(request.conversation_id, "model", chatbot_answer)
    
    return {"response": chatbot_answer}

# FastAPI route for characters
@app.get("/api/characters")
def get_characters():

    return database.character_list()