import tkinter as tk
from tkinter import messagebox
from db import create_connection

class LoginPage:
    def __init__(self, root):
        self.root = root
        self.build_ui()

    def build_ui(self):
        for w in self.root.winfo_children():
            w.destroy()
        tk.Label(self.root, text="--- Tourist Safety App ---", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Label(self.root, text="Username").pack()
        self.username = tk.Entry(self.root); self.username.pack()

        tk.Label(self.root, text="Password").pack()
        self.password = tk.Entry(self.root, show="*"); self.password.pack()

        tk.Label(self.root, text="Email").pack()
        self.email = tk.Entry(self.root); self.email.pack()

        tk.Label(self.root, text="Country").pack()
        self.country = tk.Entry(self.root); self.country.pack()

        tk.Label(self.root, text="Purpose of Visit").pack()
        self.purpose = tk.Entry(self.root); self.purpose.pack()

        tk.Button(self.root, text="Register", command=self.register).pack(pady=6)
        tk.Button(self.root, text="Login", command=self.login).pack(pady=6)

    def register(self):
        conn = create_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO users (username, password, email, country, purpose) VALUES (?, ?, ?, ?, ?)",
                    (self.username.get(), self.password.get(), self.email.get(), self.country.get(), self.purpose.get()))
        conn.commit(); conn.close()
        messagebox.showinfo("Success", "User registered successfully!")

    def login(self):
        conn = create_connection()
        cur = conn.cursor()
        cur.execute("SELECT id FROM users WHERE username=? AND password=?", (self.username.get(), self.password.get()))
        row = cur.fetchone(); conn.close()
        if row:
            user_id = row[0]
            # lazy import here to avoid circular import at module init
            from gui.dashboard import Dashboard
            Dashboard(self.root, user_id)
        else:
            messagebox.showerror("Error", "Invalid username or password")
