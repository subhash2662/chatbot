import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from .env
load_dotenv()

# Read the API key
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Check whether the key exists
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")

# Create the Groq client
client = Groq(api_key=GROQ_API_KEY)