from fastapi import FastAPI
from gateway.rules import signal_color
from datetime import datetime
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI()
track_busy = None
last_seen = None

INDEX_HTML = Path(__file__).resolve().parent.parent / "web" / "index.html"


@app.post("/sensor")
def set_sensor(value: int):
    global track_busy, last_seen
    track_busy = value

    date_time = last_seen = datetime.now()

    return {"date_and_time": date_time, "track_busy": track_busy}


@app.get("/signal")
def get_signal():
    color = None
    now = datetime.now()
    message = None
    if last_seen == None:
        message = "Last_Seen never reported"
        print(f"{message}")
        color = signal_color(1)
    elif (now - last_seen).total_seconds() > 5:
        message = "Signal arrived very late"
        print(f"{message}")
        color = signal_color(1)
    else:
        color = signal_color(track_busy)

    return {"track_busy": track_busy, "signal": color, "message":message}


@app.get("/")
def show_page():
    return FileResponse(INDEX_HTML)


if __name__ == "__main__":

    last_seen = datetime.fromisoformat("2026-12-27 11:50:04.562769")
    now = datetime.now()
    gap = (now - last_seen).total_seconds()

    print(gap)
