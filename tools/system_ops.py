import subprocess
import webbrowser

WEBSITES = {
    "github": "https://github.com",
    "leetcode": "https://leetcode.com",
    "youtube": "https://youtube.com",
}

def open_app(app_name: str) -> str:
    """Opens a local application or a bookmarked website."""
    name = app_name.lower().strip()

    try:
        if name in WEBSITES:
            webbrowser.open(WEBSITES[name])
            return f"Opened {name} in your browser."

        if name in ["vscode", "vs code", "code"]:
            subprocess.Popen(["code"], shell=True)
            return "Opening VS Code."

        if name in ["notepad"]:
            subprocess.Popen(["notepad"])
            return "Opening Notepad."

        if name in ["calc", "calculator"]:
            subprocess.Popen(["calc"])
            return "Opening Calculator."

        return f"I don't know how to open '{app_name}' yet."
    except Exception as e:
        return f"Failed to open '{app_name}': {e}"