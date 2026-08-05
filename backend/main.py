from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
import database
import chatbot
import authentification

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


class Register(BaseModel):
    username: str
    email: EmailStr
    password: str

class Login(BaseModel):
    email: EmailStr
    password: str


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


@app.post("/api/register")
def register(request: Register):
    exists = database.find_user_by_email(request.email)
    if exists:
        raise HTTPException(status_code=400, detail="User with this email already exists")

    hashed = authentification.hash_password(request.password)
    user_id = database.add_user_password(request.username, request.email, hashed)
    token = authentification.create_access_token({"sub": user_id})

    return {"token": token, "username": request.username}

@app.post("/api/login")
def login(request: Login):
    user = database.find_email(request.email)
    if not user or not authentification.verify_password(request.password, user["password"]):
        raise HTTPException(status_code=401, detail="Wrong Email or Password")

    token = authentification.create_access_token({"sub": user["_id"]})
    return {"token": token, "username": user["username"]}

def get_current_user(auth: str = Header(None)):
    if not auth or not auth.startwith("Bearer "):
        raise HTTPException(status_code=401, detail="Not authentificated")

    token = auth.split(" ")[1]
    payload = authentification.decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid Token")
    return payload["sub"]

@app.get("/api/me")
def loggedin(user_id: Depends(get_current_user)):
    return {"user_id": user_id}

