# gui/alert_monitor_page.py
import tkinter as tk
from tkinter import messagebox
import geocoder
from db import add_visit, get_recent_visits
from offline_sync import notify_authorities

class AlertMonitorPage:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.build_ui()

    def build_ui(self):
        for w in self.root.winfo_children(): w.destroy()
        self.root.title("Alert Monitor")
        tk.Label(self.root, text="Automatic Alert Monitor", font=("Arial", 14)).pack(pady=8)
        tk.Label(self.root, text="This feature records places you visit and alerts authorities\nif you repeatedly remain/return to a small area.", justify="center").pack(pady=6)

        tk.Button(self.root, text="Record Current Location Manually", command=self.record_location).pack(pady=6)
        tk.Button(self.root, text="Back", command=self.go_back).pack(pady=6)

    def record_location(self):
        # get location via IP (approximate) — replace with GPS workflow if available
        g = geocoder.ip('me')
        lat, lon = (g.latlng if g.ok else (None, None))
        if lat is None:
            messagebox.showerror("Error", "Unable to get location")
            return

        place_name = "Current Location"
        add_visit(self.user_id, place_name, lat, lon)
        # check recent visits count near this location
        count = get_recent_visits(self.user_id, lat, lon, within_minutes=30, radius_meters=50)
        # If count reaches threshold (e.g., 3), notify authorities
        if count >= 3:
            notify_authorities(self.user_id, lat, lon, reason="Repeated presence / loitering detected")
            messagebox.showwarning("Alert Sent", "Repeated presence detected. Authorities notified.")
        else:
            messagebox.showinfo("Recorded", f"Location recorded. Recent nearby visits: {count}")

    def go_back(self):
        from gui.dashboard import Dashboard
        Dashboard(self.root, self.user_id)
