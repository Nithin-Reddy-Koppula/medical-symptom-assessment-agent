"""
=========================================================
File Name : prompt_builder.py

Purpose
-------
Build the final prompt that will be sent to the Groq LLM.

Responsibilities
----------------
1. Read the system prompt from a file.
2. Combine the system prompt with the user's symptoms.
3. Return the final prompt.

Why use a separate prompt file?
-------------------------------
Keeping prompts outside the Python code makes them easier
to update without changing the application logic.
=========================================================
"""

# --------------------------------------------------------
# Import Path from pathlib
# --------------------------------------------------------
# pathlib provides an easy way to work with file paths.
from pathlib import Path


# --------------------------------------------------------
# Function: build_prompt
# --------------------------------------------------------
def build_prompt(symptoms: str) -> str:
    """
    Build the final prompt for the LLM.

    Parameters
    ----------
    symptoms : str
        Cleaned symptom text.

    Returns
    -------
    str
        Complete prompt for the Groq model.
    """

    # ----------------------------------------------------
    # Locate the prompt file
    # ----------------------------------------------------
    prompt_path = Path("prompts/medical_system_prompt.txt")

    # ----------------------------------------------------
    # Read the system prompt
    # ----------------------------------------------------
    system_prompt = prompt_path.read_text(encoding="utf-8")

    # ----------------------------------------------------
    # Combine the system prompt with user symptoms
    # ----------------------------------------------------
    final_prompt = f"""
{system_prompt}

Patient Symptoms:
{symptoms}

Provide the assessment in the requested format.
"""

    # ----------------------------------------------------
    # Return the completed prompt
    # ----------------------------------------------------
    return final_prompt