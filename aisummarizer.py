import os
import requests

# Hugging Face model endpoint
API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
API_KEY = os.getenv("HUGGINGFACE_API_KEY")
HEADERS = {"Authorization": f"Bearer {API_KEY}"}

def summarize(text):
    data = {"inputs": text}
    response = requests.post(API_URL, headers=HEADERS, json=data)
    result = response.json()
    
    # Handle different response formats
    if isinstance(result, list) and len(result) > 0:
        return result[0].get('summary_text', 'No summary found')
    elif isinstance(result, dict):
        return result.get('summary_text', str(result))
    else:
        return str(result)

if __name__ == "__main__":
    print("Paste text below, then press Enter + CTRL+Z + Enter to finish input:")
    text = ""
    while True:
        try:
            line = input()
        except EOFError:
            break
        text += line + " "
    print("\n--- SUMMARY ---\n")
    print(summarize(text))