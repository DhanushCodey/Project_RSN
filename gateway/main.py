from fastapi import FastAPI
from rules import signal_color

app = FastAPI()


@app.get("/signal")
def get_signal(track_busy: int):
    color = signal_color(track_busy)
    return {f"track_busy :{track_busy}, signal : {color}"}
