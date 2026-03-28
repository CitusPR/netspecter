from host_discovery import discover_hosts
from threading_scanner import threaded_scan
from utils import save_results
import json


def main():
    print("=== NetSpecter Network Scanner ===")

    network = input("Netz eingeben (z. B. 192.168.0.0/24): ")

    print("\n[+] Suche aktive Hosts ...")
    hosts = discover_hosts(network)

    print("\n[+] Starte Portscan (multithreaded)...")
    results = threaded_scan(hosts)

    print("\n[+] Scan fertig:\n")
    print(json.dumps(results, indent=4))

    save_results(results)


if __name__ == "__main__":
    main()