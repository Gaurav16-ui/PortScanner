"""
settings.py
Configuration settings for Professional Port Scanner
"""

# Application Information
APP_NAME = "Professional Port Scanner"
APP_VERSION = "1.0"

# Default Scan Settings
DEFAULT_HOST = "127.0.0.1"
DEFAULT_START_PORT = 1
DEFAULT_END_PORT = 1024

# Network Settings
SOCKET_TIMEOUT = 1
MAX_THREADS = 100

# Database Settings
DATABASE_PATH = "database/scans.db"

# Report Settings
CSV_REPORT_PATH = "reports/scan_results.csv"
PDF_REPORT_PATH = "reports/scan_report.pdf"

# GUI Settings
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 600

# Theme
THEME = {
    "background": "#f0f0f0",
    "button_color": "#4CAF50",
    "button_text": "#FFFFFF",
    "text_color": "#000000"
}

# Supported Services
COMMON_PORTS = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP Alternate"
}