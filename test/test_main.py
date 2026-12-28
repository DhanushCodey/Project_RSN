from gateway.main import set_sensor, get_signal
from gateway.main import app
from fastapi.testclient import TestClient
from time import sleep

client = TestClient(app)


def test_correct_sensor_values():
    set_sensor(0)
    signal_color = get_signal()
    assert signal_color.get("signal") == "GREEN"

    set_sensor(1)
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"


def test_incorrect_sensor_values():
    set_sensor("0")
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor("1")
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor("Dhanush")
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor("D. H. A. N. N. UU S. H")
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor(0.23)
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor(0.99)
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor(1.1)
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor(True)
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor(False)
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor(99)
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"

    set_sensor(-99)
    signal_color = get_signal()
    assert signal_color.get("signal") == "RED"


def test_heartbeat_protocol():
    request = client.post("/sensor", params={"value":0})
    assert request.status_code == 200

    response = client.get("/signal")
    assert response.json()["signal"] == "GREEN"

    sleep(6)

    response = client.get("/signal")
    assert response.json()["signal"] == "RED"
