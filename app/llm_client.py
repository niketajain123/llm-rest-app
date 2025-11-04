import os
import requests

def query_llm(prompt, temperature, top_p):
    endpoint = os.getenv('LLM_ENDPOINT')
    api_key = os.getenv('LLM_API_KEY')
    model= os.getenv("LLM_MODEL")
    api_version="2023-03-15-preview"
    url=f"{endpoint}/openai/deployments/{model}/chat/completions?api-version={api_version}"
    headers = {
        'api-key': api_key,
        'Content-Type': 'application/json'
    }

    payload = {
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature,
        "top_p": top_p,
        "max_tokens":1000
    }

    response = requests.post(url, headers=headers, json=payload)
    # print("Raw response:", response.text)
    response.raise_for_status()
    return response.json()['choices'][0]['message']['content']