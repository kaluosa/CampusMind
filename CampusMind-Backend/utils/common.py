from datetime import datetime


def now_str() -> str:
    return datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
