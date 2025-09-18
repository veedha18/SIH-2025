import tkinter as tk

class Dashboard:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.build_ui()

    def build_ui(self):
        for w in self.root.winfo_children():
            w.destroy()
        self.root.title("Tourist Safety Dashboard")
        self.root.geometry("800x600")

        tk.Label(self.root, text=f"Welcome (User {self.user_id})", font=("Arial", 14)).pack(pady=10)
        tk.Button(self.root, text="Translate", width=30, command=self.open_translate).pack(pady=8)
        tk.Button(self.root, text="Geofencing & SOS", width=30, command=self.open_geofence).pack(pady=8)
        tk.Button(self.root, text="Logout", width=30, command=self.logout).pack(pady=8)

    def open_translate(self):
        # lazy import to avoid circular import
        from gui.translate_page import TranslatePage
        TranslatePage(self.root, self.user_id)

    def open_geofence(self):
        from gui.geofence_page import GeofencePage
        GeofencePage(self.root, self.user_id)

    def logout(self):
        # go back to login page
        from gui.login_page import LoginPage
        LoginPage(self.root)






















# gui/dashboard.py
import tkinter as tk

class Dashboard:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.build_ui()

    def build_ui(self):
        for w in self.root.winfo_children():
            w.destroy()
        self.root.title("Tourist Safety Dashboard")
        self.root.geometry("900x700")

        tk.Label(self.root, text=f"Welcome (User {self.user_id})", font=("Arial", 14)).pack(pady=10)

        tk.Button(self.root, text="Translate", width=30, command=self.open_translate).pack(pady=6)
        tk.Button(self.root, text="Geofencing & SOS", width=30, command=self.open_geofence).pack(pady=6)
        tk.Button(self.root, text="Alert Monitor (auto-update & notify)", width=40, command=self.open_alert_monitor).pack(pady=6)
        tk.Button(self.root, text="Schedules & Places", width=30, command=self.open_schedule).pack(pady=6)
        tk.Button(self.root, text="Useful Local Apps", width=30, command=self.open_apps).pack(pady=6)
        tk.Button(self.root, text="Submit Complaint", width=30, command=self.open_complaint).pack(pady=6)
        tk.Button(self.root, text="Logout", width=30, command=self.logout).pack(pady=10)

    def open_translate(self):
        from gui.translate_page import TranslatePage
        TranslatePage(self.root, self.user_id)

    def open_geofence(self):
        from gui.geofence_page import GeofencePage
        GeofencePage(self.root, self.user_id)

    def open_alert_monitor(self):
        from gui.alert_monitor_page import AlertMonitorPage
        AlertMonitorPage(self.root, self.user_id)

    def open_schedule(self):
        from gui.schedule_page import SchedulePage
        SchedulePage(self.root, self.user_id)

    def open_apps(self):
        from gui.apps_page import AppsPage
        # pass user's country if stored (a query could fetch user country)
        AppsPage(self.root, self.user_id, user_country=None)

    def open_complaint(self):
        from gui.complaint_page import ComplaintPage
        ComplaintPage(self.root, self.user_id)

    def logout(self):
        from gui.login_page import LoginPage
        LoginPage(self.root)
