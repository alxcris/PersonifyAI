import os
from dotenv import *
from pymongo import MongoClient
from bson import ObjectId

# Conectare la database pe mongodb
load_dotenv()
MONGO_DB = os.getenv("MONGO_DB")
connect = MongoClient(MONGO_DB)

# Formam baza de date
database = connect["PersonifyAI"]
characters = database["Characters"]
users = database["Users"]

# Adaugam un caracter nou in database
def add_character(name, description, profile_image, first_message):

    new_character = {
        "name" : name,
        "description" : description,
        "profile_image" : profile_image,
        "first_message" : first_message
    }

    id_character = characters.insert_one(new_character)
    return str(id_character.inserted_id)

# We take every character from the database to print them on the screen
def character_list():
    character_list = []

    for character in characters.find():
        character["_id"] = str(character["_id"])
        character_list.append(character)
    return character_list


# Adaugam un user nou in database
def add_user(username, profile_image, email):

    new_user = {
        "username" : username,
        "profile_image" : profile_image,
        "email" : email
    }

    id_user = users.insert_one(new_user)
    return str(id_user.inserted_id)

# We take every user from the database
def user_list():
    user_list = []

    for user in users.find():
        user["_id"] = str(user["_id"])
        user_list.append(user)
    return user_list


# Function to save the messages in the database for a better memory in the conversation with the user
def save_message(conversation_id, sender, message):
    message_history = database["conversations"]
    
    new_message = {
        "sender" : sender,
        "text" : message
    }

    message_history.update_one(
        {"_id" : ObjectId(conversation_id)},        # Hashing the id
        {"$push" : {"messages" : new_message}},     # Push in the message list
        upsert = True                               # Basically upset = insert and update
    )
    return True


# Send the past messages to the AI(for a better memory)
def message_history(conversation_id):
    message_history = database["conversations"]
    conversation = message_history.find_one({"_id": ObjectId(conversation_id)})  # We search the conversation

    if not conversation or "messages" not in conversation:                      # If we dont have any messages, we dont need to look for them
        return []

    past_messages = []
    for message in conversation["messages"]:
        if message["sender"] == "user":
            sender = "user"
        else: sender = "model"
        
        message_packet = {
            "role" : sender,
            "parts" : [message["text"]]
        }

        past_messages.append(message_packet)    # We save the state of the message in the history.
    return past_messages

# Function for loging in
def find_email(email):
    user = users.emai.find_one({"email": email})
    if user:
        user["_id"] = str(user(user["_id"]))
    return user

def add_user_password(username, email, hash_password, pfp):
    new_user = {
        "username": username,
        "email": email,
        "password": hash_password,
        "profile_image": pfp,
    }

    result = users.insert_one(new_user)
    return str(result.inserted_id)