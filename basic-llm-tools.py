"""
Basic LLM Tools - Text Summarization using OpenAI API
======================================================

This script reads text from a local file and generates a concise summary
using OpenAI's language models. It's designed to run in Google Colab.

Author: Ismael Polanco P.
Repository: https://github.com/ismaelpolancop/basic-llm-tools.git

Usage:
  1. Upload text.txt file to Colab
  2. Add OpenAIKey to Colab Secrets
  3. Run this script

Requirements:
  - Google Colab environment
  - Valid OpenAI API key
  - text.txt file in Colab workspace
"""

import requests
import json
from google.colab import userdata

# Read input text file
with open("text.txt", "r") as file:
    text = file.read()

# Display the original text
print(text)

# Retrieve OpenAI API key from Colab Secrets
# Make sure to add "OpenAIKey" to Colab Secrets before running
OpenAIAPIKey = userdata.get("OpenAIKey")

# Configure HTTP headers for API authentication
headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {OpenAIAPIKey}"
}

# Build the API request payload
# Model: Language model to use (gpt-3.5-nano or compatible OpenAI model)
# Input: The prompt with instruction in Spanish + the text to summarize
payload = {
    "model": "gpt-5-nano",
    "input": f"Eres un asistente experto en proporcionar resumenes concisos. Resume el texto proporcionado de la manera mas concisa posible: \n\n{text}"
}

# Serialize payload to JSON string
payload_json = json.dumps(payload)

# Send POST request to OpenAI API
# Endpoint: OpenAI's text processing service
# Headers: Include API key for authentication
# Data: JSON payload with model and prompt
response = requests.post(
    "https://api.openai.com/v1/responses",
    headers=headers,
    data=payload_json
)

# Handle the API response
# Status 200: Request successful, extract and display the summary
# Other status: Request failed, display error code and message
if response.status_code == 200:
    print("Resumen:")
    print(response.json()['output'][1]['content'][0]['text'])
else:
    print(f"Hubo un error {response.status_code}")
    print(f"{response.text}")