import os

from dotenv import load_dotenv
from crewai import LLM

load_dotenv()

# AZURE_ENDPOINT = os.getenv("OPENAI_ENDPOINT")
# AZURE_API_VERSION = os.getenv("OPENAI_API_VERSION")
# AZURE_API_KEY = os.getenv("OPENAI_API_KEY")
# AZURE_DEPLOYMENT = os.getenv("OPENAI_MODEL_NAME")

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
# llm = LLM(
#     model=f"azure/{AZURE_DEPLOYMENT}",
#     endpoint=AZURE_ENDPOINT,
#     api_key=AZURE_API_KEY,
#     api_version=AZURE_API_VERSION
# )


llm = LLM(
model="gemini/gemini-3.5-flash-lite",    
api_key=os.getenv("GEMINI_API_KEY")
)