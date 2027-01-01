import requests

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

if __name__ == "__main__":
    print(ask_signal())