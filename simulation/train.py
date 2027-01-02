import requests
from time import sleep

URL = "http://127.0.0.1:8000/signal"

def ask_signal():
    try:
        response = requests.get(
            URL,
            timeout=2,
        )
        color = request.json()["signal"]
        return color
    except requests.RequestException as e:
        print(f"Warning : {e}")
        return "RED"

def run_train():
    position = 0

    while True:
        print(f"position : {position}")
        position += 2
        if position > 100:
            position = 0
        sleep(0.5)

if __name__ == "__main__":
    run_train()