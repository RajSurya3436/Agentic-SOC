import random
import string
from sheets_tool import get_sheets_service, SHEET_ID

ALERT_TYPES = [
    ("Brute Force", "Multiple failed SSH login attempts detected"),
    ("Port Scan", "Sequential port scanning detected from source"),
    ("DDoS", "Unusually high traffic volume detected"),
    ("Malware", "Suspicious process execution detected on host"),
    ("SQL Injection", "Malicious SQL patterns detected in web request"),
    ("Phishing", "Suspicious email link clicked by user"),
    ("Data Exfiltration", "Large outbound data transfer detected"),
    ("Ransomware", "File encryption activity detected on system"),
    ("Man in the Middle", "ARP spoofing detected on network"),
    ("Privilege Escalation", "Unauthorized admin access attempt detected"),
]

def random_ip():
    return f"{random.randint(1,255)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,255)}"

def generate_alert_id(index):
    return f"ALT{str(index).zfill(4)}"

def generate_alerts(count=100):
    service = get_sheets_service()
    sheet = service.spreadsheets()

    rows = []
    for i in range(1, count + 1):
        alert_type, description = random.choice(ALERT_TYPES)
        rows.append([
            generate_alert_id(i),
            alert_type,
            random_ip(),
            description,
            "Pending"
        ])

    sheet.values().append(
        spreadsheetId=SHEET_ID,
        range='Sheet1!A:E',
        valueInputOption='RAW',
        body={'values': rows}
    ).execute()

    print(f"{count} alerts added to Google Sheet!")

if __name__ == "__main__":
    generate_alerts(100)