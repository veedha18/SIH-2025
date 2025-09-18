import tkinter as tk
from tkinter import messagebox
from googletrans import Translator

class TranslatePage:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.build_ui()

    def build_ui(self):
        for w in self.root.winfo_children():
            w.destroy()
        self.root.title("Translate Page")
        tk.Label(self.root, text="Enter text to translate:").pack()
        self.text = tk.Entry(self.root, width=60); self.text.pack(pady=4)
        tk.Label(self.root, text="Translate to (language code, e.g., hi):").pack()
        self.lang = tk.Entry(self.root); self.lang.pack(pady=4)
        tk.Button(self.root, text="Translate", command=self.translate_text).pack(pady=6)
        self.result = tk.Label(self.root, text="", fg="blue"); self.result.pack(pady=6)
        tk.Button(self.root, text="Back", command=self.go_back).pack(pady=6)

    def translate_text(self):
        tr = Translator()
        try:
            translated = tr.translate(self.text.get(), dest=self.lang.get())
            self.result.config(text=translated.text)
        except Exception as e:
            self.result.config(text=f"Error: {e}")

    def go_back(self):
        from gui.dashboard import Dashboard
        Dashboard(self.root, self.user_id)
