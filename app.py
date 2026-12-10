from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

patient_data = {
    "heart_rate": 0,
    "spo2": 0,
    "temperature": 0,
    "device_status": "OFFLINE"
}


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/update", methods=["POST"])
def update_data():

    global patient_data

    data = request.json

    patient_data["heart_rate"] = data["heart_rate"]
    patient_data["spo2"] = data["spo2"]
    patient_data["temperature"] = data["temperature"]
    patient_data["device_status"] = "ONLINE"

    return jsonify({
        "message": "Data received successfully"
    })


@app.route("/data")
def get_data():

    return jsonify(patient_data)


@app.route("/alerts")
def alerts():

    alert_list = []

    if patient_data["heart_rate"] > 100:
        alert_list.append("High Heart Rate")

    if patient_data["spo2"] < 95:
        alert_list.append("Low SpO2")

    if patient_data["temperature"] > 38:
        alert_list.append("High Temperature")

    return jsonify({
        "alerts": alert_list
    })


if __name__ == "__main__":
    app.run(debug=True)