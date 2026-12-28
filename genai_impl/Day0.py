# day00_test.py - checks that the coursep setup works 
import sys 
import os 
from dotenv import load_dotenv 
import pandas as pd 
import numpy as np 
from google import genai 
# 1. Check Python version 
print("Python version:", sys.version.split()[0]) 
# 2. Check that we are inside the venv 
print("Using venv:", sys.prefix != sys.base_prefix) 
4 / 7
# 3. Check pandas and numpy 
print("pandas:", pd.__version__, "| numpy:", np.__version__) 
# 4. Load the API key from .env 
load_dotenv() 
key = os.getenv("GEMINI_API_KEY") 
print("API key found:", key is not None) 
# 5. Ask Gemini one question 
client = genai.Client()  # reads GEMINI_API_KEY automatically 
response = client.models.generate_content( 
model="gemini-3.5-flash-lite",  # check the current name in AI Studio 
contents="give me a motivated welcome message", 
) 
print("Gemini says:", response.text)