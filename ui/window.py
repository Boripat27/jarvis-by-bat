from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QLineEdit, QPushButton, QLabel
from core.engine import JarvisEngine


class JarvisWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("JARVIS by แบท v0.4 Core")
        self.resize(750, 650)

        self.engine = JarvisEngine()

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)

        self.input = QLineEdit()
        self.input.setPlaceholderText("สั่งงาน JARVIS... เช่น ขอเปิดกูเกิลหน่อย")

        self.button = QPushButton("ส่ง")
        self.button.clicked.connect(self.send_message)
        self.input.returnPressed.connect(self.send_message)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("🤖 JARVIS by แบท v0.4 Core"))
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

        answer = self.engine.process(text)

        self.chat.append(f"JARVIS: {answer}\n")