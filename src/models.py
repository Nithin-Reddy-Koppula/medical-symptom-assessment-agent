"""
=========================================================
File Name : models.py

Purpose:
--------
This file defines the request and response models
used by the FastAPI application.

Why do we need models?
----------------------
Models help FastAPI:

1. Validate incoming data.
2. Validate outgoing data.
3. Generate Swagger documentation.
4. Prevent invalid requests.

=========================================================
"""

# --------------------------------------------------------
# Import BaseModel
# --------------------------------------------------------
# BaseModel is provided by Pydantic.
# It automatically validates incoming JSON data.
from pydantic import BaseModel

# --------------------------------------------------------
# Request Model
# --------------------------------------------------------
# This model defines what the client must send.
#
# Example:
#
# {
#     "symptoms": "fever, headache"
# }
#
class SymptomRequest(BaseModel):
    """
    Represents the incoming request.

    Attributes
    ----------
    symptoms : str
        Symptoms entered by the user.
    """

    symptoms: str

# --------------------------------------------------------
# Response Model
# --------------------------------------------------------
# This model defines what FastAPI returns.
#
# Example:
#
# {
#     "assessment": "...",
#     "disclaimer": "..."
# }
#
class SymptomResponse(BaseModel):
    """
    Represents the API response.

    Attributes
    ----------
    assessment : str
        AI-generated medical assessment.

    disclaimer : str
        Medical disclaimer shown to the user.
    """

    assessment: str

    disclaimer: str