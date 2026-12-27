from gateway.rules import signal_color


def test_correct_check_args_passed():
    assert signal_color(0) == "GREEN"
    assert signal_color(1) == "RED"

def test_incorrect_check_args_passed():
    assert signal_color("0") == "RED"
    assert signal_color("1") == "RED"
    assert signal_color(True) == "RED"
    assert signal_color(False) == "RED"
    assert signal_color(0.5) == "RED"
    assert signal_color(-0.5) == "RED"
    assert signal_color(99) == "RED"
    assert signal_color(-99) == "RED"
    assert signal_color("DHANUSH") == "RED"
    assert signal_color("D--H--A--N--U--S--H") == "RED"
