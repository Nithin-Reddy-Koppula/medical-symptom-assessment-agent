"""
=========================================================
File Name : history.py

Purpose
-------
Save every medical assessment into a JSON file.

Responsibilities
----------------
1. Read previous assessments.
2. Add the latest assessment.
3. Save the updated history.

=========================================================
"""

import json
import os
from datetime import datetime

# --------------------------------------------------------
# History file path
# --------------------------------------------------------

HISTORY_FILE = "history/assessments.json"

# --------------------------------------------------------
# Ensure history folder exists
# --------------------------------------------------------

os.makedirs("history", exist_ok=True)

# --------------------------------------------------------
# Create history file if it doesn't exist
# --------------------------------------------------------

if not os.path.exists(HISTORY_FILE):
    with open(HISTORY_FILE, "w") as file:
        json.dump([], file)


# --------------------------------------------------------
# Function: save_assessment
# --------------------------------------------------------

def save_assessment(symptoms: str, assessment: str):

    # Read existing history
    with open(HISTORY_FILE, "r") as file:
        history = json.load(file)

    # Create new record
    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "symptoms": symptoms,
        "assessment": assessment
    }

    # Add to history
    history.append(record)

    # Save updated history
    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)