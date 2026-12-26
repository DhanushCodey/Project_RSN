from fastapi import FastAPI
from rules import signal_color
from datetime import datetime

app = FastAPI()
track_busy = None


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
