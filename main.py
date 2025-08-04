import tkinter as tk
import requests

# Replace this with your actual API key
API_KEY = "TQ+yaDKlv00SStHiCNUj8g==sgZZ2QLjoYm7Hw1M"

# Function to fetch and display a science fact
def get_science_fact():
    try:
        url = "https://api.api-ninjas.com/v1/facts?category=science"
        headers = {
            "X-Api-Key": API_KEY.strip()  # strip just in case there's whitespace
        }
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            data = response.json()
            fact = data[0].get("fact", "No fact found!")
            fact_label.config(text=f"🔬 {fact}")
        else:
            fact_label.config(text=f"API Error: {response.status_code}\n{response.text}")
    except Exception as e:
        fact_label.config(text=f"Exception: {e}")

# Tkinter setup
root = tk.Tk()
root.title("Science Facts App")
root.geometry("550x300")
root.configure(bg="#f5fff3")  # soft mint

title_label = tk.Label(root, text="🔬 Random Science Fact", font=("Helvetica", 18, "bold"), bg="#f5fff3")
title_label.pack(pady=10)

fact_label = tk.Label(root, text="Click to discover a science gem!", wraplength=520, bg="#f5fff3", justify="center", font=("Helvetica", 12))
fact_label.pack(pady=20)

get_fact_button = tk.Button(root, text="Get Science Fact", command=get_science_fact, bg="#4CAF50", fg="white", font=("Helvetica", 12, "bold"))
get_fact_button.pack(pady=10)

root.mainloop()