from flask import Flask, request, jsonify
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)

EXCEL_FILE = "mpesa_payments.xlsx"

# Create Excel file if not exists
if not os.path.exists(EXCEL_FILE):
    df = pd.DataFrame(columns=[
        "TransactionCode",
        "Amount",
        "PhoneNumber",
        "PayerName",
        "Date",
        "Time"
    ])
    df.to_excel(EXCEL_FILE, index=False)

@app.route("/")
def home():
    return "M-Pesa server running"

@app.route("/validation", methods=["POST"])
def validation():
    return jsonify({"ResultCode": 0, "ResultDesc": "Accepted"})

@app.route("/confirmation", methods=["POST"])
def confirmation():
    data = request.json

    transaction_code = data.get("TransID")
    amount = data.get("TransAmount")
    phone = data.get("MSISDN")
    name = f"{data.get('FirstName', '')} {data.get('LastName', '')}"

    now = datetime.now()

    df = pd.read_excel(EXCEL_FILE)
    df.loc[len(df)] = [
        transaction_code,
        amount,
        phone,
        name.strip(),
        now.date(),
        now.time()
    ]
    df.to_excel(EXCEL_FILE, index=False)

    return jsonify({"ResultCode": 0, "ResultDesc": "Accepted"})

if __name__ == "__main__":
    print("Starting M-Pesa server...")
    app.run(host="0.0.0.0", port=5000, debug=True)


