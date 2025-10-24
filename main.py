import requests

# ✅ Updated Hugging Face API URL
api_url = "https://api-inference.huggingface.co/models/distilbert/distilbert-base-uncased-finetuned-sst-2-english"

# Replace with your Hugging Face API key
headers = {
    "Authorization": "Bearer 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"
}

# Text for sentiment analysis
text = "I despise food."

# Send request
response = requests.post(api_url, headers=headers, json={"inputs": text})

# Handle response
if response.status_code == 200:
    result = response.json()
    print(f"✅ Sentiment: {result[0][0]['label']} with confidence score: {result[0][0]['score']:.2f}")
else:
    print(f"❌ Error: {response.status_code} - {response.text}")
