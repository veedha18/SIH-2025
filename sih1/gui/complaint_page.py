# gui/complaint_page.py
import tkinter as tk
from tkinter import messagebox
from db import add_complaint
from offline_sync import send_complaint_email

class ComplaintPage:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.build_ui()

    def build_ui(self):
        for w in self.root.winfo_children(): w.destroy()
        self.root.title("Submit Complaint")
        tk.Label(self.root, text="Complaint Form", font=("Arial", 14)).pack(pady=8)

        tk.Label(self.root, text="Title").pack()
        self.title_entry = tk.Entry(self.root, width=80); self.title_entry.pack(pady=4)

        tk.Label(self.root, text="Description").pack()
        self.desc_text = tk.Text(self.root, height=8, width=80); self.desc_text.pack(pady=4)

        tk.Button(self.root, text="Submit Complaint", bg="blue", fg="white", command=self.submit).pack(pady=8)
        tk.Button(self.root, text="Back", command=self.go_back).pack(pady=6)

    def submit(self):
        title = self.title_entry.get().strip()
        desc = self.desc_text.get("1.0", "end").strip()
        if not title or not desc:
            messagebox.showerror("Error", "Please provide title and description.")
            return
        add_complaint(self.user_id, title, desc)
        # Try to send email to admin (may be offline)
        sent = send_complaint_email(self.user_id, title, desc)
        if sent:
            messagebox.showinfo("Submitted", "Complaint submitted and emailed to admin.")
        else:
            messagebox.showinfo("Submitted", "Complaint saved locally. It will be emailed when internet is available.")
        # go back to dashboard
        from gui.dashboard import Dashboard
        Dashboard(self.root, self.user_id)

    def go_back(self):
        from gui.dashboard import Dashboard
        Dashboard(self.root, self.user_id)
