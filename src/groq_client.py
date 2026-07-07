"""
=========================================================
File Name : groq_client.py

Purpose
-------
This file communicates with the Groq API.

Responsibilities
----------------
1. Load the API Key from the .env file.
2. Create a Groq client.
3. Send prompts to the LLM.
4. Return the generated response.

=========================================================
"""

# --------------------------------------------------------
# Import os
# --------------------------------------------------------
# Used to read environment variables.
import os

# --------------------------------------------------------
# Import load_dotenv
# --------------------------------------------------------
# Reads variables from the .env file.
from dotenv import load_dotenv

# --------------------------------------------------------
# Import Groq SDK
# --------------------------------------------------------
from groq import Groq

# --------------------------------------------------------
# Load environment variables
# --------------------------------------------------------
# This loads the values from the .env file into memory.
load_dotenv()

# --------------------------------------------------------
# Read API Key
# --------------------------------------------------------
# The API key is stored securely in the .env file.
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# --------------------------------------------------------
# Create Groq Client
# --------------------------------------------------------
client = Groq(
    api_key=GROQ_API_KEY
)


# --------------------------------------------------------
# Function: get_llm_response
# --------------------------------------------------------
def get_llm_response(prompt: str) -> str:
    """
    Send a prompt to the Groq model and return the response.

    Parameters
    ----------
    prompt : str
        The complete prompt created by the Prompt Builder.

    Returns
    -------
    str
        AI-generated response.
    """

    try:

        # ----------------------------------------------
        # Send request to Groq
        # ----------------------------------------------
        response = client.chat.completions.create(

            # LLM Model
            model="llama-3.3-70b-versatile",

            # Conversation messages
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            # Controls randomness
            temperature=0.3,

            # Maximum response length
            max_tokens=500
        )

        # ----------------------------------------------
        # Return AI response
        # ----------------------------------------------
        return response.choices[0].message.content

    except Exception as e:

        raise Exception(f"Groq API Error: {str(e)}")