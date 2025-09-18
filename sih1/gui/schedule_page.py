# gui/schedule_page.py
import tkinter as tk
from tkinter import messagebox
import folium
import webbrowser
import os
from db import get_schedules

class SchedulePage:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.build_ui()

    def build_ui(self):
        for w in self.root.winfo_children(): w.destroy()
        self.root.title("Schedules & Places")
        tk.Label(self.root, text="Schedules (open/close times)", font=("Arial", 14)).pack(pady=8)

        rows = get_schedules()
        if not rows:
            tk.Label(self.root, text="No schedules found. (Admin can add schedules to DB.)").pack(pady=6)
        else:
            for r in rows:
                pid, place_name, desc, open_t, close_t, lat, lon = r
                frame = tk.Frame(self.root, bd=1, relief="solid", padx=6, pady=6)
                frame.pack(fill="x", padx=8, pady=4)
                tk.Label(frame, text=f"{place_name} ({open_t} - {close_t})", font=("Arial", 11, "bold")).pack(anchor="w")
                tk.Label(frame, text=(desc or "")).pack(anchor="w")
                if lat and lon:
                    tk.Button(frame, text="Open small map", command=lambda a=lat,b=lon: self.open_map(a,b)).pack(side="left", padx=6)
                    tk.Button(frame, text="Get Directions (browser)", command=lambda a=lat,b=lon: self.open_directions(a,b)).pack(side="left", padx=6)

        tk.Button(self.root, text="Back", command=self.go_back).pack(pady=8)

    def open_map(self, lat, lon):
        # create a simple folium map and open in browser
        m = folium.Map(location=[lat, lon], zoom_start=16)
        folium.Marker([lat, lon], tooltip="Destination").add_to(m)
        filename = os.path.abspath("schedule_map.html")
        m.save(filename)
        webbrowser.open(f"file://{filename}")

    def open_directions(self, lat, lon):
        # open Google Maps directions from approximate current location (IP) to dest
        # We'll open a Google Maps direction link with 'current location' as origin
        url = f"https://www.google.com/maps/dir/?api=1&destination={lat},{lon}"
        webbrowser.open(url)

    def go_back(self):
        from gui.dashboard import Dashboard
        Dashboard(self.root, self.user_id)
