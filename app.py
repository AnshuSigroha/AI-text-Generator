from tkinter import filedialog
from google import genai 

import os

client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY")
) 
import tkinter as tk
from tkinter import ttk, messagebox
def update_word_count():
    text=output_box.get("1.0","end-1c")
    words=len(text.split())
    word_count_label.config(text=f"Word Count:{words}")
def generate_text():
    topic = topic_entry.get().strip()
    audience = audience_entry.get().strip()
    content_type = type_box.get()

    if not topic or not audience:
        messagebox.showwarning(
            "Missing information",
            "Please enter the topic and audience."
        )
        return

    
    prompt = f"""
    You are a professional AI text generator.

    Topic: {topic}
    Target audience: {audience}
    Content type: {content_type}

    Generate high-quality, original and engaging content.
    Follow the requested content type carefully.
    """
    
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        result = response.text
    
    except Exception as e:
        messagebox.showerror(
            "AI Generation Error",
            f"Something went wrong: {e}"
        )
        return
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, result)
    update_word_count()
def copy_text():
    text = output_box.get("1.0", tk.END).strip()

    if text:
        window.clipboard_clear()
        window.clipboard_append(text)
        messagebox.showinfo("Copied", "Text copied successfully!")
    else:
        messagebox.showwarning("Empty", "Generate some text first.")


def clear_all():
    topic_entry.delete(0, tk.END)
    audience_entry.delete(0, tk.END)
    output_box.delete("1.0", tk.END)
    update_word_count()
    type_box.set("Paragraph")
def download_text():
    text = output_box.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning(
            "Empty",
            "Generate some text before downloading."
        )
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(text)

        messagebox.showinfo(
            "Success",
            "Text saved successfully!"
        )


window = tk.Tk()
window.title("AI Text Generator")
window.geometry("600x620")
window.configure(bg="#f2f4f8")

title = tk.Label(
    window,
    text="AI TEXT GENERATOR",
    font=("Arial", 22, "bold"),
    bg="#f2f4f8"
)
title.pack(pady=20)

tk.Label(window, text="Enter your topic:",
         bg="#f2f4f8").pack()

topic_entry = tk.Entry(window, width=55)
topic_entry.pack(pady=7)

tk.Label(window, text="Target audience:",
         bg="#f2f4f8").pack()

audience_entry = tk.Entry(window, width=55)
audience_entry.pack(pady=7)

tk.Label(window, text="Choose content type:",
         bg="#f2f4f8").pack()

type_box = ttk.Combobox(
    window,
    values=[
        "Paragraph",
        "Introduction",
        "Social Media Caption",
        "Email"
    ],
    state="readonly",
    width=30
)
type_box.set("Paragraph")
type_box.pack(pady=10)

generate_button = tk.Button(
    window,
    text="GENERATE TEXT",
    command=generate_text,
    bg="#2563eb",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=8
)
generate_button.pack(pady=10)

tk.Label(window, text="Generated Text:",
         bg="#f2f4f8").pack()

output_box = tk.Text(window, height=9, width=65)
output_box.pack(pady=10)
word_count_label = tk.Label(
    window,
    text="Word Count: 0",
    bg="#f2f4f8",
    font=("Arial", 10, "bold")
)
word_count_label.pack(pady=5)

copy_button = tk.Button(
    window,
    text="COPY TEXT",
    command=copy_text,
    bg="#16a34a",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=8
)
copy_button.pack(pady=5)

clear_button = tk.Button(
    window,
    text="CLEAR",
    command=clear_all,
    bg="#dc2626",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=8
)
clear_button.pack(pady=5)
download_button = tk.Button(
    window,
    text="Download TXT",
    command=download_text
)
download_button.pack(pady=5)



window.mainloop()