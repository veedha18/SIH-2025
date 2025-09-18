# geofence_page_quick.py  (paste into gui/geofence_page.py or call from it)
import tkinter as tk
from tkinter import messagebox
from db import create_connection
import folium
import geocoder
import webbrowser
import os
from offline_sync import sync_sos

class GeofencePage:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.build_ui()

    def build_ui(self):
        for w in self.root.winfo_children(): w.destroy()
        self.root.title("Geofencing & SOS")
        tk.Label(self.root, text="Map View (browser will open)", font=("Arial", 14)).pack(pady=6)

        # get approximate location
        g = geocoder.ip('me')
        lat, lon = (g.latlng if g.ok else (12.9716, 77.5946))

        # create map with folium and save
        m = folium.Map(location=[lat, lon], zoom_start=15)
        folium.Marker([lat, lon], tooltip="You are here").add_to(m)
        filename = os.path.abspath("map.html")
        m.save(filename)

        # button to open the map in browser
        tk.Button(self.root, text="Open map in browser", command=lambda: webbrowser.open(f"file://{filename}")).pack(pady=8)

        # SOS button
        tk.Button(self.root, text="SOS", bg="red", fg="white", width=20,
                  command=lambda: self.send_sos(lat, lon)).pack(pady=8)

        tk.Button(self.root, text="Back", command=self.go_back).pack(pady=6)

    def send_sos(self, lat, lon):
        message = "Help needed!"
        conn = create_connection()
        cur = conn.cursor()
        cur.execute("INSERT INTO sos_alerts (user_id, message, latitude, longitude) VALUES (?, ?, ?, ?)",
                    (self.user_id, message, lat, lon))
        conn.commit(); conn.close()
        messagebox.showinfo("SOS", f"Saved SOS at {lat},{lon}")
        sync_sos()

    def go_back(self):
        from gui.dashboard import Dashboard
        Dashboard(self.root, self.user_id)
