import sys
import os



if getattr(sys, "frozen", False):
    BASE_DIR = getattr(sys, "_MEIPASS")
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))


APP_DATA_DIR = os.getenv("LOCALAPPDATA") or os.path.expanduser("~")


def get_asset(filename: str) -> str:
    return os.path.join(BASE_DIR, "assets", filename)
