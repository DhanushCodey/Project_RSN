from fastapi import FastAPI
from rules import signal_color
from datetime import datetime

app = FastAPI()
track_busy = None
last_seen = None


@app.post("/sensor")
def set_sensor(value: int):
    global track_busy
    track_busy = value

    now = datetime.now()

    date_time = now.strftime("%Y-%m-%d %H:%M:%S")

    return {"date_and_time": date_time, "track_busy": track_busy}


@app.get("/signal")
def get_signal():
    color = signal_color(track_busy)
    return {"track_busy": track_busy, "signal": color}

if __name__ == "__main__":
    now = datetime.now()
    time = datetime.fromisoformat("2026-12-27 11:50:04.562769")
    print(now - time)
