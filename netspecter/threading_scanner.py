import threading
from port_scanner import scan_ports
from utils import get_hostname

results = []
lock = threading.Lock()


def scan_host(ip):
    hostname = get_hostname(ip)
    open_ports = scan_ports(ip)

    host_result = {
        "ip": ip,
        "hostname": hostname,
        "open_ports": open_ports
    }

    with lock:
        results.append(host_result)


def threaded_scan(hosts):
    global results
    results = []

    threads = []

    for host in hosts:
        t = threading.Thread(target=scan_host, args=(host,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return results