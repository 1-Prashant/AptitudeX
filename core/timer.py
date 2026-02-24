"""Timer utilities."""
import time


def get_current_time():
    return time.time()


def elapsed(start_time):
    return round(time.time() - start_time, 2)


def format_time(seconds: float) -> str:
    seconds = int(seconds)
    m, s = divmod(seconds, 60)
    return f"{m:02d}:{s:02d}"