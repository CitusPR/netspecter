import socket

COMMON_PORTS = [21, 22, 80, 135, 139, 443, 445, 3389, 8080]


def scan_ports(ip):
    open_ports = []

    for port in COMMON_PORTS:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)

            result = sock.connect_ex((ip, port))

            if result == 0:
                print(f"    [OPEN] {ip}:{port}")
                open_ports.append(port)

            sock.close()
        except:
            pass

    return open_ports