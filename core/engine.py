from ai.ollama_client import OllamaClient
from core.tool_manager import ToolManager


class JarvisEngine:
    def __init__(self):
        self.ai = OllamaClient()
        self.tools = ToolManager()
        self.messages = []

    def process(self, text: str) -> str:
        tool_result = self.tools.run(text)

        if tool_result is not None:
            return tool_result

        self.messages.append({"role": "user", "content": text})
        answer = self.ai.chat(self.messages)
        self.messages.append({"role": "assistant", "content": answer})

        return answer