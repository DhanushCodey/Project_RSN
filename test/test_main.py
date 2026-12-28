from gateway.main import set_sensor, get_signal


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
