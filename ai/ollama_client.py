import requests

class OllamaClient:
    def __init__(self, model="qwen3:8b"):
        self.model = model
        self.url = "http://localhost:11434/api/chat"

    def chat(self, messages):
        try:
            response = requests.post(
                self.url,
                json={
                    "model": self.model,
                    "messages": messages,
                    "stream": False
                },
                timeout=120
            )
            response.raise_for_status()
            return response.json()["message"]["content"]
        except Exception as e:
            return f"เกิดข้อผิดพลาดในการเชื่อมต่อ Ollama: {e}"