# config.py
import os
from dotenv import load_dotenv
load_dotenv() # This loads variables from .env

# Google API Key for Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GOOGLE_CSE_ID = os.getenv("GOOGLE_CSE_ID")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY") # This is often the same as GEMINI_API_KEY but can be separate.

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Please set the environment variable.")
if not GOOGLE_CSE_ID:
    raise ValueError("GOOGLE_CSE_ID not found. Please set the environment variable.")
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Please set the environment variable.")