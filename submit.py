from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Airtable Configuration
AIRTABLE_API_KEY = " patyJebznVSSmbMBQ"
AIRTABLE_BASE_ID = "appEUKQrHi57qaaKN"
AIRTABLE_TABLE_NAME = "Payne Ventures Leads"

def get_table_id():
    """Helper to find the true Table ID from the Table Name."""
    url = f"https://api.airtable.com/v0/meta/bases/{AIRTABLE_BASE_ID}/tables"
    headers = {"Authorization": f"Bearer {AIRTABLE_API_KEY}"}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        tables = response.json().get('tables', [])
        for table in tables:
            if table['name'] == AIRTABLE_TABLE_NAME:
                return table['id']
    return None

@app.route('/submit', methods=['POST'])
def submit_lead():
    try:
        data = request.json
        table_id = get_table_id()
        
        if not table_id:
            return jsonify({"error": "Airtable table not found"}), 500

        # Prepare payload mapping form fields to Airtable fields
        payload = {
            "fields": {
                "Individual": data.get('fullName'),
                "Business Name": data.get('businessName'),
                "Phone": data.get('phone'),
                "Email": data.get('email'),
                "Service Needed": data.get('service'),
                "Urgency": data.get('urgency'),
                "Message": data.get('message'),
                "Source": "HVAC Website",
                "Date Submitted": datetime.now().strftime("%Y-%m-%d"),
                "Status": "New",
                "Lead Score": 0
            }
        }

        url = f"https://api.airtable.com/v0/{AIRTABLE_BASE_ID}/{table_id}"
        headers = {
            "Authorization": f"Bearer {AIRTABLE_API_KEY}",
            "Content-Type": "application/json"
        }

        response = requests.post(url, json=payload, headers=headers)
        
        if response.status_code == 200:
            return jsonify({"success": True, "message": "Lead captured"}), 200
        else:
            return jsonify({"error": response.text}), response.status_code

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000, debug=True)
