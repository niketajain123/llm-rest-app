import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class to hold all environment variables and app settings."""

    # LLM API configuration
    LLM_API_KEY = os.getenv("LLM_API_KEY")
    LLM_ENDPOINT = os.getenv("LLM_ENDPOINT")
    LLM_MODEL = os.getenv("LLM_MODEL")

    # Optional: Default values for LLM parameters
    DEFAULT_TEMPERATURE = float(os.getenv("DEFAULT_TEMPERATURE", 0.7))
    DEFAULT_TOP_P = float(os.getenv("DEFAULT_TOP_P", 0.9))
    # DEFAULT_TOP_K = int(os.getenv("DEFAULT_TOP_K", 50))

    # Logging level
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")