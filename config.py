import os
from dotenv import load_dotenv

load_dotenv()

SERP_API_KEY = os.getenv("SERP_API_KEY")
HF_TOKEN = os.getenv("HF_TOKEN")

MODEL_NAME = "meta-llama/Meta-Llama-3-8B-Instruct"