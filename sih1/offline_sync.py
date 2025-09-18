# offline_sync.py
import sqlite3
import socket
import smtplib
from email.message import EmailMessage
from db import create_connection
from datetime import datetime

DB_PATH = "tourist_app.db"

# Configure these for emailing
SENDER_EMAIL = "veedhu18@gmail.com"
SENDER_PASSWORD = "veedha@#18"
ADMIN_EMAIL = "veedhaup@gmail.com"   # where alerts & complaints are sent

def check_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True
    except OSError:
        return False

def send_email_alert(to_email, subject, body):
    msg = EmailMessage()
    msg.set_content(body)
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email
    try:
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        print("Email send failed:", e)
        return False

def sync_sos():
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, user_id, message, latitude, longitude, timestamp FROM sos_alerts")
    alerts = cur.fetchall()
    if not alerts:
        conn.close()
        return
    if not check_internet():
        conn.close()
        return
    for alert in alerts:
        aid, uid, message, lat, lon, ts = alert
        body = f"SOS Alert\nUser ID: {uid}\nMessage: {message}\nLocation: {lat}, {lon}\nTime: {ts}"
        ok = send_email_alert(ADMIN_EMAIL, "SOS Alert from Tourist App", body)
        if ok:
            cur.execute("DELETE FROM sos_alerts WHERE id=?", (aid,))
    conn.commit()
    conn.close()

def notify_authorities(user_id, lat, lon, reason="Repeated presence detected"):
    """
    Called when repeated presence is detected. Stores an sos_alert row and attempts immediate sync/email.
    """
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO sos_alerts (user_id, message, latitude, longitude) VALUES (?, ?, ?, ?)",
                (user_id, reason, lat, lon))
    conn.commit()
    conn.close()
    # try to sync immediately
    if check_internet():
        sync_sos()

def send_complaint_email(user_id, title, description):
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
    body = f"New Complaint\nUser ID: {user_id}\nTitle: {title}\nDescription: {description}\nTime: {timestamp}"
    if check_internet():
        return send_email_alert(ADMIN_EMAIL, "Tourist Complaint", body)
    else:
        # offline: just return False; complaint is already stored in DB by caller
        return False
