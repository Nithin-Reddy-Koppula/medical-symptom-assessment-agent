"""
=========================================================
File Name : logger.py

Purpose
-------
Configure application logging.

Responsibilities
----------------
1. Create a log file.
2. Record INFO, WARNING and ERROR messages.
3. Display logs in both terminal and log file.

=========================================================
"""

import logging
import os

# --------------------------------------------------------
# Create logs folder if it doesn't exist
# --------------------------------------------------------

os.makedirs("logs", exist_ok=True)

# --------------------------------------------------------
# Configure logging
# --------------------------------------------------------

logging.basicConfig(

    level=logging.INFO,

    format="%(asctime)s | %(levelname)s | %(message)s",

    handlers=[

        logging.FileHandler("logs/application.log"),

        logging.StreamHandler()

    ]
)

# --------------------------------------------------------
# Create logger object
# --------------------------------------------------------

logger = logging.getLogger(__name__)