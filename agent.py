# agent.py
import os
import json
import smtplib
from email.mime.text import MIMEText

# ==== 1️⃣ Load your LLM API key ====
LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_ENDPOINT = os.getenv("LLM_ENDPOINT") or "https://api.openai.com/v1/chat/completions"

# ==== 2️⃣ Define the daily prompt ====
DAILY_PROMPT = """
You are my personal assistant. Summarize the top 3 tech news headlines for today in Urdu (Roman script) and give a short actionable tip for each.
"""

# ==== 3️⃣ Call the LLM ====
def ask_llm(prompt: str) -> str:
    import requests
    headers = {"Authorization": f"Bearer {LLM_API_KEY}"}
    data = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 500,
        "temperature": 0.7
    }
    response = requests.post(LLM_ENDPOINT, headers=headers, json=data)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]

# ==== 4️⃣ Send result via email ====
def send_email(body: str):
    sender = "your.email@gmail.com"
    receiver = "your.email@gmail.com"
    password = os.getenv("SMTP_PASSWORD")

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = "📬 Daily AI Agent Report"
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.send_message(msg)

def main():
    result = ask_llm(DAILY_PROMPT)
    send_email(result)

if __name__ == "__main__":
    main()
