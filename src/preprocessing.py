"""
=========================================================
File Name : preprocessing.py

Purpose:
--------
This file cleans and normalizes the user's symptom input
before it is sent to the LLM.

Why is preprocessing important?
-------------------------------
Different users type symptoms in different formats.

Example Inputs:
---------------
FEVER
Headache
Dry COUGH!!!

fever headache

 fever,   headache

After preprocessing:

fever headache dry cough

This improves prompt quality and helps the LLM
produce more consistent responses.

=========================================================
"""

# --------------------------------------------------------
# Import Regular Expressions
# --------------------------------------------------------
# The 're' module helps remove unwanted characters
# using pattern matching.
import re


# --------------------------------------------------------
# Function: preprocess_input
# --------------------------------------------------------
def preprocess_input(symptoms: str) -> str:
    """
    Clean and normalize the user's symptom input.

    Parameters
    ----------
    symptoms : str
        Raw symptom text entered by the user.

    Returns
    -------
    str
        Cleaned symptom string.
    """

    # ------------------------------------------
    # Remove spaces at the beginning and end
    # ------------------------------------------
    symptoms = symptoms.strip()

    # ------------------------------------------
    # Convert all text to lowercase
    # ------------------------------------------
    symptoms = symptoms.lower()

    # ------------------------------------------
    # Remove special characters
    #
    # Example:
    # fever!!!
    #
    # becomes
    #
    # fever
    # ------------------------------------------
    symptoms = re.sub(r"[^a-zA-Z0-9\s]", "", symptoms)

    # ------------------------------------------
    # Replace multiple spaces with one space
    #
    # Example:
    #
    # fever      headache
    #
    # becomes
    #
    # fever headache
    # ------------------------------------------
    symptoms = re.sub(r"\s+", " ", symptoms)

    # ------------------------------------------
    # Return cleaned text
    # ------------------------------------------
    return symptoms