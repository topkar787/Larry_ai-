from datetime import datetime
from pathlib import Path

NOTES_FILE = Path("memory/notes.md")

def add_note(text: str) -> str:
    """Appends a timestamped note to memory/notes.md."""
    try:
        NOTES_FILE.parent.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        with NOTES_FILE.open("a", encoding="utf-8") as f:
            f.write(f"- [{timestamp}] {text}\n")
        return "Note saved."
    except Exception as e:
        return f"Could not save note: {e}"

def read_notes() -> str:
    """Reads all saved notes from memory/notes.md."""
    try:
        if not NOTES_FILE.exists():
            return "No notes found yet."
        content = NOTES_FILE.read_text(encoding="utf-8").strip()
        return content if content else "Your notes file is empty."
    except Exception as e:
        return f"Could not read notes: {e}"