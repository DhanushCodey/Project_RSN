import requests
from time import sleep
from sensor import fake_sensor

URL = "http://127.0.0.1:8000/signal"



def ask_signal():
    try:
        response = requests.get(
            URL,
            timeout=2,
        )
        color = response.json()["signal"]
        return color
    except requests.RequestException as e:
        print(f"Warning : {e}")
        return "RED"


def run_train():
    position = 0
    waiting_time = 0

    while True:

        if position > 40 and position <= 70:
                fake_sensor(1)
                print("Train is at the platform")
        else:
                fake_sensor(0)

        color = ask_signal()
        print(f"position : {position}, color : {color}")

        if position == 40 and color != "GREEN":
            print("Train is waiting at signal")
        elif position == 60 and waiting_time < 5:
            print("People are getting in")
            waiting_time += 1
        else:
            position += 2
            if position > 100:
                position = 0
                waiting_time = 0
        sleep(0.5)


if __name__ == "__main__":
    run_train()
