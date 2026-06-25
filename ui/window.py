from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QLineEdit, QPushButton, QLabel
from ai.ollama_client import OllamaClient
from tools.launcher import open_program


class JarvisWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("JARVIS by แบท v0.3")
        self.resize(750, 650)

        self.ai = OllamaClient()
        self.messages = []

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)

        self.input = QLineEdit()
        self.input.setPlaceholderText("สั่งงาน JARVIS... เช่น ขอเปิดกูเกิลหน่อย")

        self.button = QPushButton("ส่ง")
        self.button.clicked.connect(self.send_message)
        self.input.returnPressed.connect(self.send_message)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("🤖 JARVIS by แบท v0.3"))
        layout.addWidget(self.chat)
        layout.addWidget(self.input)
        layout.addWidget(self.button)

        self.setLayout(layout)

    def send_message(self):
        text = self.input.text().strip()

        if not text:
            return

        self.input.clear()
        self.chat.append(f"คุณ: {text}")

        lower = text.lower()
        command_words = ["เปิด", "เข้า", "ขอเปิด", "ช่วยเปิด"]

        if any(word in lower for word in command_words):
            result = open_program(lower)
            self.chat.append(f"JARVIS: {result}\n")
            return

        self.messages.append({"role": "user", "content": text})
        answer = self.ai.chat(self.messages)

        self.chat.append(f"JARVIS: {answer}\n")
        self.messages.append({"role": "assistant", "content": answer})