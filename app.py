from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import pandas as pd

app = Flask(__name__)
CORS(app)

data_store = []

@app.route("/")
def home():
    return "Climate Monitor API Running"

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.json

    electricity = float(data["electricity"])
    diesel = float(data["diesel"])
    month = data["month"]
    week = data["week"]

    electricity_emission = electricity * 0.82
    diesel_emission = diesel * 2.68
    total = electricity_emission + diesel_emission

    record = {
        "month": month,
        "week": week,
        "electricity": electricity,
        "diesel": diesel,
        "total": total
    }

    data_store.append(record)

    return jsonify({
        "electricity_emission": electricity_emission,
        "diesel_emission": diesel_emission,
        "total": total,
        "records": data_store
    })

@app.route("/undo", methods=["POST"])
def undo():
    if data_store:
        data_store.pop()
    return jsonify(data_store)

@app.route("/dataset", methods=["GET"])
def dataset():
    df = pd.read_csv("emission_dataset_1000_rows.csv")
    return jsonify(df.head(100).to_dict(orient="records"))

@app.route("/report", methods=["GET"])
def report():
    df = pd.DataFrame(data_store)
    file = "report.xlsx"
    df.to_excel(file, index=False)
    return send_file(file, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)