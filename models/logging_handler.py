from datetime import datetime


def write_error_log(message: str):
    with open("error_log.log", "a", encoding="utf8") as error_log:
        error_log.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}\n")