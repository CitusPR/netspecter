import json
import os
import socket
from datetime import datetime


def get_hostname(ip):
    try:
        hostname = socket.gethostbyaddr(ip)[0]
        return hostname
    except:
        return "Unbekannt"


def save_results(results):
    if not os.path.exists("results"):
        os.makedirs("results")

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"results/scan_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)

    print(f"\n[+] Ergebnisse gespeichert in: {filename}")