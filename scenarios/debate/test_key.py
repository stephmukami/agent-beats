import os
from dotenv import load_dotenv
from google import genai

env_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(env_path, override=True)

print("GOOGLE_API_KEY =", os.getenv("GOOGLE_API_KEY"))

client = genai.Client()
print("Client reinitialized successfully!")
