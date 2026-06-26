"""
scanner.py
Professional Multi-threaded Port Scanner
"""

import socket
import threading

from settings import (
    SOCKET_TIMEOUT,
    COMMON_PORTS
)

from database import (
    save_scan_result
)

from utils import (
    log_info,
    log_error,
    log_exception
)


class PortScanner:

    def __init__(self):

        self.open_ports = []

        self.lock = threading.Lock()

    def get_service_name(self, port):

        if port in COMMON_PORTS:
            return COMMON_PORTS[port]

        try:
            return socket.getservbyport(port)

        except:
            return "Unknown"

    def scan_port(self, host, port):

        try:

            sock = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            sock.settimeout(
                SOCKET_TIMEOUT
            )

            result = sock.connect_ex(
                (host, port)
            )

            if result == 0:

                service = self.get_service_name(
                    port
                )

                with self.lock:

                    self.open_ports.append(
                        (
                            port,
                            service,
                            "OPEN"
                        )
                    )

                save_scan_result(
                    host,
                    port,
                    service,
                    "OPEN"
                )

                log_info(
                    f"OPEN | {host}:{port} | {service}"
                )

            sock.close()

        except Exception as error:

            log_exception(error)

    def start_scan(
        self,
        host,
        start_port,
        end_port,
        progress_callback=None
    ):

        self.open_ports.clear()

        total_ports = (
            end_port - start_port + 1
        )

        scanned = 0

        threads = []

        log_info(
            f"Scan Started | "
            f"{host} | "
            f"{start_port}-{end_port}"
        )

        for port in range(
            start_port,
            end_port + 1
        ):

            thread = threading.Thread(
                target=self.scan_port,
                args=(host, port)
            )

            threads.append(thread)

            thread.start()

            scanned += 1

            if progress_callback:

                progress_callback(
                    scanned,
                    total_ports
                )

        for thread in threads:
            thread.join()

        log_info(
            f"Scan Finished | "
            f"{host}"
        )

        return self.open_ports

    def get_open_ports(self):

        return self.open_ports


if __name__ == "__main__":

    from database import create_database

    create_database()

    scanner = PortScanner()

    results = scanner.start_scan(
        "127.0.0.1",
        1,
        1024
    )

    print("\nOPEN PORTS\n")

    for port, service, status in results:

        print(
            f"Port: {port} | "
            f"{service} | "
            f"{status}"
        )