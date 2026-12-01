import socket
import sys
from datetime import datetime

TARGET = "IP_DEL_OBJETIVO"
START_PORT = 1
END_PORT = 1024
OUTPUT_FILE = "scan_results.txt"
TIMEOUT = 0.5


def resolve_target(target):
    try:
        return socket.gethostbyname(target)
    except socket.gaierror:
        print("[-] No se pudo resolver el nombre del objetivo.")
        sys.exit(1)


def scan_ports(target_ip):
    print(
        f"[+] Escaneando {TARGET} ({target_ip}) "
        f"desde el puerto {START_PORT} hasta el {END_PORT}"
    )
    print(f"[+] Inicio: {datetime.now()}\n")

    try:
        for port in range(START_PORT, END_PORT + 1):
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(TIMEOUT)
                result = sock.connect_ex((target_ip, port))

                if result == 0:
                    try:
                        service = socket.getservbyport(port, "tcp")
                    except OSError:
                        service = "desconocido"

                    message = f"[ABIERTO] Puerto {port} ({service})"
                    print(message)

                    with open(OUTPUT_FILE, "a", encoding="utf-8") as file:
                        file.write(message + "\n")
                else:
                    print(f"[-] Puerto {port} cerrado o filtrado")

    except KeyboardInterrupt:
        print("\n[!] Escaneo detenido por el usuario.")
        sys.exit(130)

    print(f"\n[+] Finalizado: {datetime.now()}")


if __name__ == "__main__":
    target_ip = resolve_target(TARGET)
    scan_ports(target_ip)
