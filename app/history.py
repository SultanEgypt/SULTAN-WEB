import os
from datetime import datetime

RESULTS_DIR = "app/results"


def get_history():
    history = []

    if not os.path.exists(RESULTS_DIR):
        return history

    for file in os.listdir(RESULTS_DIR):
        path = os.path.join(RESULTS_DIR, file)

        if os.path.isfile(path):
            history.append({
                "name": file,
                "size": round(os.path.getsize(path) / 1024, 2),
                "date": datetime.fromtimestamp(
                    os.path.getmtime(path)
                ).strftime("%Y-%m-%d %H:%M:%S")
            })

    history.sort(key=lambda x: x["date"], reverse=True)

    return history