from google.oauth2 import service_account
from googleapiclient.discovery import build

# Scopes define what access we need
SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/drive'
]

# Your Google Sheet ID (grab from the sheet URL)
# https://docs.google.com/spreadsheets/d/THIS_PART_HERE/edit
SHEET_ID = "1kjllbe2WYHQbSspVK8YLSc6MosDp5WQekPf6_NV8WPA"

def get_sheets_service():
    creds = service_account.Credentials.from_service_account_file(
        'credentials.json',
        scopes=SCOPES
    )
    service = build('sheets', 'v4', credentials=creds)
    return service

def read_alerts():
    service = get_sheets_service()
    sheet = service.spreadsheets()
    result = sheet.values().get(
        spreadsheetId=SHEET_ID,
        range='Sheet1!A:E'
    ).execute()
    rows = result.get('values', [])
    return rows

def write_incident(alert_id, severity, summary, action):
    service = get_sheets_service()
    sheet = service.spreadsheets()
    
    values = [[alert_id, severity, summary, action]]
    
    sheet.values().append(
        spreadsheetId=SHEET_ID,
        range='Incidents!A:D',
        valueInputOption='RAW',
        body={'values': values}
    ).execute()
    
    print(f"Incident {alert_id} written to Incidents sheet.")
    
if __name__ == "__main__":
    # Test read
    alerts = read_alerts()
    print("Alerts:", alerts)
    
    # Test write
    write_incident("ALT001", "HIGH", "Multiple failed SSH logins detected", "Block IP 192.168.1.10")

