import google.generativeai as genai
import os
from dotenv import *


# Configuring the API
load_dotenv()
api_key = os.getenv("GEN_AI")
client = genai.configure(api_key=api_key)


# Function that stores in the conversation and returns the response to the prompt
def generate_answer(character_name, character_description, user_message, conversation_history):
    model = genai.GenerativeModel(
        model_name = 'gemini-3-flash',
        system_instruction = f"You are {character_name}. Your description: {character_description}. Always answer like this character, Do not mention that you are an AI."
    )

    chat = model.start_chat(history = conversation_history)
    response = chat.send_message(user_message)

    return response.text