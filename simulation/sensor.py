import requests
from time import sleep
URL = "http://127.0.0.1:8000/sensor"


def fake_sensor(value: int):
    try:
        response = requests.post(
            URL,
            params={"value":value},
            timeout=2
        )
        print(response.json())
    except requests.RequestException as e:
        print(f"Could not reach gateway : {e}")


if __name__ == "__main__":
    fake_sensor_injection()
