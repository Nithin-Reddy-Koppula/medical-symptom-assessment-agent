# Import Python's built-in logging module
import logging

# Configure the logging system
logging.basicConfig(

    # Name of the log file where all logs will be stored
    filename="medical_agent.log",

    # Log messages of INFO level and above
    # Levels: DEBUG < INFO < WARNING < ERROR < CRITICAL
    level=logging.INFO,

    # Format of each log entry
    # %(asctime)s  -> Date and time of the log
    # %(levelname)s -> Log level (INFO, ERROR, etc.)
    # %(message)s  -> Actual log message
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# Create a logger object for this module
# This logger will be used throughout the application
logger = logging.getLogger(__name__)