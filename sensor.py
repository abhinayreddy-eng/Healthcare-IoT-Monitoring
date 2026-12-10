import random
import time
import requests

while True:

    heart_rate = random.randint(60, 120)
    spo2 = random.randint(90, 100)
    temperature = round(random.uniform(36.0, 39.5), 1)

    data = {
        "heart_rate": heart_rate,
        "spo2": spo2,
        "temperature": temperature
    }

    try:

        response = requests.post(
            "http://127.0.0.1:5000/update",
            json=data
        )

        print("-----------------------------")
        print("Healthcare IoT Device")
        print("Heart Rate :", heart_rate, "BPM")
        print("SpO2       :", spo2, "%")
        print("Temperature:", temperature, "°C")

    except Exception as e:

        print("Server not running")

    time.sleep(3)