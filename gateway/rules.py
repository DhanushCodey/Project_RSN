def is_track_free(track_busy: int) -> bool:
    if isinstance(track_busy, bool) or isinstance(track_busy, str) or not isinstance(track_busy, int):
        raise ValueError(
            f"INVALID-ENTRY, need 0 or 1 but got {type(track_busy).__name__} : {track_busy}")
    elif track_busy == 0:
        return True
    elif track_busy == 1:
        return False

    raise ValueError(f"INVALID-ENTRY, need 0 or 1 but got {(track_busy)}")


def signal_color(track_busy: int) -> str:
    try:
        if is_track_free(track_busy):
            return "GREEN"
        return "RED"
    except (ValueError, TypeError) as e:
        print(f"WARNING, {e}")
        return "RED"


if __name__ == "__main__":
    print(signal_color(0))
    print(signal_color(1))
    print(signal_color(True))
    print(signal_color(False))
    print(signal_color(-0.5))
    print(signal_color(0.5))
    print(signal_color("Dhanush"))
