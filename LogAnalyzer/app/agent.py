import ollama
from app.prompts import SYSTEM_PROMPT

class LogAgent:
    def __init__(self, model="llama3"):
        self.model = model
        self.history = [{
            "role":"system", "content": SYSTEM_PROMPT
        }]

    def call_llm(self):
        response = ollama.chat(
            model=self.model,
            messages=self.history,
            options={"temperature":0}
        )
        reply = response["message"]["content"]
        return reply
    
    def add_user_message(self, content: str):
        self.history.append({
            "role":"user",
            "content": content
        })

    def add_assistant_message(self, content: str):
        self.history.append({"role": "assistant", "content": content})