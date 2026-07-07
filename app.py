"""
=========================================================
File Name : app.py

Purpose:
--------
This is the entry point of the FastAPI application.

Responsibilities:
-----------------
1. Create the FastAPI application.
2. Register all API routes.
3. Expose the root endpoint (/).
4. Start the backend server.

=========================================================
"""

# --------------------------------------------------------
# Import FastAPI framework
# --------------------------------------------------------
# FastAPI is used to create REST APIs.
from fastapi import FastAPI

# --------------------------------------------------------
# Import router
# --------------------------------------------------------
# The router contains all API endpoints such as /predict.
from src.routes import router

# --------------------------------------------------------
# Create FastAPI application object
# --------------------------------------------------------
# This object represents our backend application.
app = FastAPI(

    # Application title shown in Swagger UI
    title="Medical Symptom Assessment Agent",

    # Short description shown in Swagger UI
    description="AI-powered symptom assessment using Groq LLM",

    # API version
    version="1.0.0"
)

# --------------------------------------------------------
# Register all routes
# --------------------------------------------------------
# Every endpoint inside routes.py becomes available.
app.include_router(router)

# --------------------------------------------------------
# Root Endpoint
# --------------------------------------------------------
# This endpoint is called when someone visits:
#
# http://127.0.0.1:8000/
#
# It is mainly used to check whether the server is running.
@app.get("/")
def home():
    """
    Root endpoint.

    Returns
    -------
    dict
        Simple status message.
    """

    return {
        "message": "Medical Symptom Assessment Agent is running!"
    }


