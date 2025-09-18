import tkinter as tk
from db import setup_db
from gui.login_page import LoginPage

if __name__ == "__main__":
    setup_db()
    root = tk.Tk()
    root.title("Tourist Safety App")
    root.geometry("800x600")
    app = LoginPage(root)   # start with login page
    root.mainloop()
