import os
import subprocess

PROGRAMS = {
    "chrome": {
        "path": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "keywords": ["chrome", "google", "กูเกิล", "โครม", "เว็บ"]
    },
    "discord": {
        "path": os.path.expandvars(r"%LocalAppData%\Discord\Update.exe"),
        "keywords": ["discord", "ดิส", "ดิสคอร์ด"]
    },
    "steam": {
        "path": r"C:\Program Files (x86)\Steam\Steam.exe",
        "keywords": ["steam", "สตีม"]
    },
    "notepad": {
        "path": "notepad.exe",
        "keywords": ["notepad", "โน้ต", "จด"]
    },
    "calc": {
        "path": "calc.exe",
        "keywords": ["calc", "calculator", "เครื่องคิดเลข"]
    },
    "explorer": {
        "path": "explorer.exe",
        "keywords": ["explorer", "โฟลเดอร์", "ไฟล์"]
    },
}

def detect_program(text):
    text = text.lower()
    for program, data in PROGRAMS.items():
        for keyword in data["keywords"]:
            if keyword in text:
                return program
    return None

def open_program(name):
    program = detect_program(name)

    if program is None:
        return "ยังไม่รู้จักโปรแกรมนี้ครับ"

    try:
        subprocess.Popen(PROGRAMS[program]["path"])
        return f"เปิด {program} เรียบร้อยแล้ว"
    except Exception as e:
        return f"เปิดโปรแกรมไม่ได้: {e}"