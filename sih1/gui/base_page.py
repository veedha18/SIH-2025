import tkinter as tk

class BasePage(tk.Frame):
    def __init__(self, parent, controller_app):
        super().__init__(parent)
        self.parent = parent           # container frame
        self.controller_app = controller_app  # the main tk.Tk() instance
        # store a dict on the root app to share state (like current_user_id)
        if not hasattr(self.controller_app, "app_state"):
            self.controller_app.app_state = {}
    def show(self):
        self.pack(fill="both", expand=True)
    def hide(self):
        self.pack_forget()
