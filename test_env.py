from dotenv import load_dotenv
import os

load_dotenv()

# Never print the key itself
print("GEMINI_API_KEY is set:", bool(os.getenv("GEMINI_API_KEY")))
