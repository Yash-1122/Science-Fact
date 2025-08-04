import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import requests
import os
from datetime import datetime

# --- CONFIG ---
API_KEY = "TQ+yaDKlv00SStHiCNUj8g==sgZZ2QLjoYm7Hw1M"
SAVE_DIR = "C:\\SavedFactos"
SAVE_FILE = os.path.join(SAVE_DIR, "saved_facts.fc")
ICON_PATH = "light-bulb.ico"  # Optional

# --- Ensure Save Directory Exists ---
os.makedirs(SAVE_DIR, exist_ok=True)

# --- Fact Fetcher ---
def fetch_fact():
    try:
        url = "https://api.api-ninjas.com/v1/facts?category=science"
        headers = {"X-Api-Key": API_KEY.strip()}
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            return response.json()[0].get("fact", "No fact found.")
        return f"API Error: {response.status_code}"
    except Exception as e:
        return f"Error: {e}"

# --- Viewer Loader ---
def load_saved_facts():
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as file:
            content = file.read().strip()
        entries = [entry.strip() for entry in content.split('---') if entry.strip()]
        formatted = ""
        for i, entry in enumerate(entries, 1):
            lines = entry.splitlines()
            fact = lines[0] if lines else "No fact"
            timestamp = lines[1].replace("Saved:", "").strip() if len(lines) > 1 else "Unknown"
            formatted += f"🔹 Entry {i}\n🕒 {timestamp}\n🧠 {fact}\n\n"
        return formatted
    except FileNotFoundError:
        return "No saved facts yet."
    except Exception as e:
        return f"Error loading facts: {e}"

# --- Save & Auto-Refresh Viewer ---
def save_fact():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    fact = fact_label.cget("text")
    with open(SAVE_FILE, "a", encoding="utf-8") as file:
        file.write(f"{fact}\nSaved: {timestamp}\n---\n")
    saved_label.config(text="Saved ✔")
    refresh_viewer()

# --- Clear Facts ---
def clear_facts():
    confirm = messagebox.askyesno("Clear Archive", "This will permanently delete all saved facts. Continue?")
    if confirm:
        open(SAVE_FILE, "w", encoding="utf-8").close()
        refresh_viewer()

# --- Refresh Viewer Tab ---
def refresh_viewer():
    fact_viewer.config(state="normal")
    fact_viewer.delete(1.0, tk.END)
    fact_viewer.insert(tk.END, load_saved_facts())
    fact_viewer.config(state="disabled")

# --- Next Fact ---
def show_next_fact():
    fact_label.config(text=fetch_fact())
    saved_label.config(text="")

# --- GUI ---
root = tk.Tk()
root.title("Science Fact Center")
root.geometry("600x420")
root.configure(bg="#f5f5f5")

# Optional Icon
try:
    root.iconbitmap(ICON_PATH)
except Exception:
    pass

# --- Tabs ---
tabs = ttk.Notebook(root)
tabs.pack(fill="both", expand=True)

# --- Saver Tab ---
saver_tab = tk.Frame(tabs, bg="#f5f5f5")
tabs.add(saver_tab, text="🧪 Saver")

fact_label = tk.Label(saver_tab, text=fetch_fact(), wraplength=560, justify="center",
                      font=("Helvetica", 11), bg="#f5f5f5")
fact_label.pack(pady=25)

btn_frame = tk.Frame(saver_tab, bg="#f5f5f5")
btn_frame.pack()

tk.Button(btn_frame, text="Save", command=save_fact,
          bg="#37474F", fg="#FAFAFA", relief="flat", padx=20, pady=5,
          font=("Helvetica", 10)).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="Next", command=show_next_fact,
          bg="#90A4AE", fg="#FAFAFA", relief="flat", padx=20, pady=5,
          font=("Helvetica", 10)).grid(row=0, column=1, padx=10)

saved_label = tk.Label(saver_tab, text="", bg="#f5f5f5", font=("Helvetica", 9), fg="green")
saved_label.pack(pady=10)

# --- Viewer Tab ---
viewer_tab = tk.Frame(tabs, bg="#e8f5e9")
tabs.add(viewer_tab, text="📚 Viewer")

viewer_title = tk.Label(viewer_tab, text="🗃️ Your Science Archive",
                        font=("Helvetica", 13, "bold"), bg="#e8f5e9")
viewer_title.pack(pady=10)

fact_viewer = scrolledtext.ScrolledText(viewer_tab, wrap=tk.WORD, font=("Helvetica", 10),
                                        bg="white", width=70, height=15)
fact_viewer.pack(padx=10, pady=(10, 5))
fact_viewer.insert(tk.END, load_saved_facts())
fact_viewer.config(state="disabled")

tk.Button(viewer_tab, text="Clear Archive", command=clear_facts,
          bg="#FF7043", fg="#FFFFFF", relief="flat", font=("Helvetica", 10),
          padx=15, pady=4).pack(pady=(5, 10))

# --- Launch ---
root.mainloop()