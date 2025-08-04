import tkinter as tk
from tkinter import scrolledtext

SAVE_FILE = "saved_facts.fc"

# Load and format saved facts
def load_facts():
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as file:
            content = file.read().strip()
        entries = [entry.strip() for entry in content.split('---') if entry.strip()]
        formatted = ""
        for i, entry in enumerate(entries, 1):
            lines = entry.splitlines()
            fact_line = lines[0] if lines else "No fact"
            timestamp = lines[1].replace("Saved:", "").strip() if len(lines) > 1 else "Unknown"
            formatted += f"🔹 Entry {i}\n🕒 {timestamp}\n🧠 {fact_line}\n\n"
        return formatted
    except FileNotFoundError:
        return "No facts saved yet!"
    except Exception as e:
        return f"Error loading facts: {e}"

# GUI setup
viewer_root = tk.Tk()
viewer_root.title("📚 Science Fact Archive Viewer")
viewer_root.geometry("600x400")
viewer_root.configure(bg="mint cream")

title_label = tk.Label(viewer_root, text="🗃️ Saved Science Facts", 
                       font=("Helvetica", 14, "bold"), bg="mint cream")
title_label.pack(pady=10)

fact_display = scrolledtext.ScrolledText(viewer_root, wrap=tk.WORD, font=("Helvetica", 11),
                                         bg="white", width=70, height=20)
fact_display.pack(padx=10, pady=10)
fact_display.insert(tk.END, load_facts())
fact_display.config(state="disabled")

viewer_root.mainloop()