# gui/apps_page.py
import tkinter as tk
import webbrowser

# Example mapping. Extend as needed.
APPS_BY_COUNTRY = {
    "India": [
        ("Food delivery - Zomato", "https://www.zomato.com"),
        ("Cab - Ola", "https://www.olacabs.com"),
        ("Payment - Paytm", "https://paytm.com")
    ],
    "France": [
        ("Food delivery - Deliveroo", "https://deliveroo.fr"),
        ("Cab - Bolt", "https://bolt.eu"),
        ("Payment - Lydia", "https://lydia-app.com")
    ],
    "USA": [
        ("Food - Uber Eats", "https://www.ubereats.com"),
        ("Cab - Uber", "https://www.uber.com"),
        ("Payment - Venmo", "https://venmo.com")
    ]
}

class AppsPage:
    def __init__(self, root, user_id, user_country=None):
        self.root = root
        self.user_id = user_id
        self.user_country = user_country
        self.build_ui()

    def build_ui(self):
        for w in self.root.winfo_children(): w.destroy()
        self.root.title("Useful Local Apps")
        tk.Label(self.root, text="Local Apps & Services", font=("Arial", 14)).pack(pady=8)

        # show dropdown to select country or use provided
        countries = list(APPS_BY_COUNTRY.keys())
        if not self.user_country:
            tk.Label(self.root, text="Select country:").pack()
            self.var_country = tk.StringVar(value=countries[0])
            opt = tk.OptionMenu(self.root, self.var_country, *countries)
            opt.pack(pady=4)
            tk.Button(self.root, text="Show apps", command=self.show_apps).pack(pady=6)
        else:
            self.var_country = tk.StringVar(value=self.user_country)
            self.show_apps()

        tk.Button(self.root, text="Back", command=self.go_back).pack(pady=8)

    def show_apps(self):
        # remove any previous list
        for w in self.root.pack_slaves():
            # do not remove back button and header etc - a simple approach:
            pass
        country = self.var_country.get()
        apps = APPS_BY_COUNTRY.get(country, [])
        frame = tk.Frame(self.root)
        frame.pack(pady=6)
        if not apps:
            tk.Label(frame, text="No apps listed for this country.").pack()
        for name, url in apps:
            btn = tk.Button(frame, text=name, command=lambda u=url: webbrowser.open(u))
            btn.pack(fill="x", padx=6, pady=3)

    def go_back(self):
        from gui.dashboard import Dashboard
        Dashboard(self.root, self.user_id)
