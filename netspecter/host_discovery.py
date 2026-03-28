import subprocess
import ipaddress
import threading

active_hosts = []
lock = threading.Lock()


def ping_host(ip):
    result = subprocess.run(
        ["ping", "-n", "1", "-w", "200", str(ip)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    if result.returncode == 0:
        with lock:
            print(f"[+] Host aktiv: {ip}")
            active_hosts.append(str(ip))


def discover_hosts(network):
    global active_hosts
    active_hosts = []

    net = ipaddress.ip_network(network, strict=False)
    threads = []

    for ip in net.hosts():
        thread = threading.Thread(target=ping_host, args=(ip,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    return active_hosts