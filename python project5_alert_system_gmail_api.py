import os
import json
import csv
import time
import random
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

# -----------------------
# Device List (Simulation)
# -----------------------
devices = ["Switch1", "Router1", "Firewall1", "AP1"]

# -----------------------
# Simulation Mode: Device Status
# -----------------------
def simulate_status(device):
    status = random.choice(["UP", "UP", "UP", "DOWN"])  # mostly UP
    return {"device": device, "status": status, "time": str(datetime.now())}

# -----------------------
# Save CSV Report
# -----------------------
def save_csv(data):
    filename = "alert_report.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Device", "Status", "Timestamp"])
        for entry in data:
            writer.writerow([entry["device"], entry["status"], entry["time"]])
    print(f"✔ CSV Saved: {filename}")

# -----------------------
# Save JSON Report
# -----------------------
def save_json(data):
    filename = "alert_report.json"
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
    print(f"✔ JSON Saved: {filename}")

# -----------------------
# Send Real Email Alert (Gmail App Password)
# -----------------------
def send_email(down_devices):
    sender = "zeeshan.javed@iub.edu.pk"        # Your Gmail
    receiver = "zeeshanjaved6767@gmail.com"    # Receiver email
    password = "vsdjixcrmiihecvk"              # Your Gmail App Password

    subject = "Network Alert: DOWN Devices"
    body = f"The following devices are DOWN:\n{', '.join(down_devices)}"

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = receiver

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()
        print(f"📧 Email Alert Sent to {receiver}:\n{body}\n")
    except Exception as e:
        print("❌ Email sending failed:", e)

# -----------------------
# MAIN SCRIPT
# -----------------------
print("\nStarting Network Automation Alert System...\n")
time.sleep(1)

results = []

for device in devices:
    status = simulate_status(device)
    results.append(status)
    print(f"Checked {device}: {status['status']}")
    time.sleep(0.5)

# Save Reports
save_csv(results)
save_json(results)

# Send Alerts for DOWN devices
down_devices = [d["device"] for d in results if d["status"] == "DOWN"]
if down_devices:
    send_email(down_devices)
    print("⚠ DOWN Devices Found:", down_devices)
else:
    print("✔ All Devices UP!")

print("\nProject 5 Completed Successfully! 🚀")
