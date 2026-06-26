"""
utils.py
Utility functions for Professional Port Scanner
"""

import socket
import ipaddress
from datetime import datetime
import logging
import os


# -----------------------------
# Logging Setup
# -----------------------------

LOG_FOLDER = "logs"
LOG_FILE = "logs/scanner.log"

os.makedirs(LOG_FOLDER, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# -----------------------------
# IP Address Validation
# -----------------------------

def validate_ip(ip_address):
    """
    Check whether the IP address is valid
    """

    try:
        ipaddress.ip_address(ip_address)
        return True

    except ValueError:
        return False


# -----------------------------
# Hostname Validation
# -----------------------------

def validate_hostname(hostname):
    """
    Check whether hostname can be resolved
    """

    try:
        socket.gethostbyname(hostname)
        return True

    except socket.error:
        return False


# -----------------------------
# Resolve Hostname -> IP
# -----------------------------

def resolve_hostname(hostname):
    """
    Convert hostname to IP address
    """

    try:
        return socket.gethostbyname(hostname)

    except socket.error:
        return None


# -----------------------------
# Port Validation
# -----------------------------

def validate_port(port):
    """
    Check if port is valid
    """

    try:
        port = int(port)

        if 1 <= port <= 65535:
            return True

        return False

    except:
        return False


# -----------------------------
# Port Range Validation
# -----------------------------

def validate_port_range(start_port, end_port):

    if not validate_port(start_port):
        return False

    if not validate_port(end_port):
        return False

    if int(start_port) > int(end_port):
        return False

    return True


# -----------------------------
# Timestamp Generator
# -----------------------------

def get_timestamp():

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


# -----------------------------
# Logging Helpers
# -----------------------------

def log_info(message):

    logging.info(message)


def log_error(message):

    logging.error(message)


# -----------------------------
# Save Error to Log
# -----------------------------

def log_exception(error):

    logging.exception(str(error))


# -----------------------------
# Format Scan Result
# -----------------------------

def format_scan_result(
    host,
    port,
    service,
    status
):

    return (
        f"[{get_timestamp()}] "
        f"{host} | "
        f"Port: {port} | "
        f"Service: {service} | "
        f"Status: {status}"
    )


# -----------------------------
# Test Mode
# -----------------------------

if __name__ == "__main__":

    print("Testing Utils Module")
    print()

    print(
        "IP Valid:",
        validate_ip("127.0.0.1")
    )

    print(
        "Hostname Valid:",
        validate_hostname("google.com")
    )

    print(
        "Resolved:",
        resolve_hostname("google.com")
    )

    print(
        "Port Valid:",
        validate_port(80)
    )

    print(
        "Port Range:",
        validate_port_range(
            1,
            1024
        )
    )

    print(
        format_scan_result(
            "127.0.0.1",
            80,
            "HTTP",
            "OPEN"
        )
    )

    log_info("Utils Test Successful")