from dotenv import load_dotenv
import os
import requests

load_dotenv()

print("✔️ ENV Loaded")
print("HUGGINGFACE_API_KEY:", os.getenv("HUGGINGFACE_API_KEY"))

API_URL = "https://api-inference.huggingface.co/models/sshleifer/distilbart-cnn-12-6"
headers = {"Authorization": "Bearer " + os.getenv("HUGGINGFACE_API_KEY")}
payload = {"inputs": "Summarize this clearly: This is a test sentence for summarization."}
response = requests.post(API_URL, headers=headers, json=payload)
print(response.status_code, response.text)
