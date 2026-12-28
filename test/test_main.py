from gateway.main import set_sensor, get_signal
from gateway.main import app
from fastapi.testclient import TestClient
from time import sleep

client = TestClient(app)


def test_correct_sensor_values():
    request = client.post("/sensor", params={"value": 0})
    response = client.get("/signal")
    assert response.json()["signal"] == "GREEN"

    request = client.post("/sensor", params={"value": 1})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"

    request = client.post("/sensor", params={"value": "0"})
    response = client.get("/signal")
    assert response.json()["signal"] == "GREEN"

    request = client.post("/sensor", params={"value": "1"})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"


def test_incorrect_sensor_values():

    request = client.post("/sensor", params={"value": "Dhanush"})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"

    request = client.post("/sensor", params={"value": "bns. lknwlqn. #@@*()"})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"

    request = client.post("/sensor", params={"value": 0.99})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"

    request = client.post("/sensor", params={"value": 1.01})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"

    request = client.post("/sensor", params={"value": -0.99})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"

    request = client.post("/sensor", params={"value":True})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"

    request = client.post("/sensor", params={"value": False})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"

    request = client.post("/sensor", params={"value": 99})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"

    request = client.post("/sensor", params={"value":-99})
    response = client.get("/signal")
    assert response.json()["signal"] == "RED"


def test_heartbeat_protocol():
    request = client.post("/sensor", params={"value": 0})
    assert request.status_code == 200

    response = client.get("/signal")
    assert response.json()["signal"] == "GREEN"

    sleep(6)

    response = client.get("/signal")
    assert response.json()["signal"] == "RED"


def test_wrong_params():
    request = client.post("/sensor", params={"value": "abc"})
    assert request.status_code == 422
