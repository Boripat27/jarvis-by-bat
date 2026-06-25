from tools.launcher import open_program


class ToolManager:
    def run(self, command_text: str) -> str | None:
        text = command_text.lower()

        command_words = ["เปิด", "เข้า", "ขอเปิด", "ช่วยเปิด"]

        if any(word in text for word in command_words):
            return open_program(text)

        return None