import requests

# Replace this URL each time you start a new Colab session
SERVER_URL = "PASTE_YOUR_TUNNEL_URL_HERE/v1/chat/completions"

while True:
    prompt = input("\nYou: ")
    if prompt.lower() in ["exit", "quit"]:
        break
    response = requests.post(SERVER_URL, json={
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    })
    reply = response.json()["choices"][0]["message"]["content"]
    print(f"\nAI: {reply}")
