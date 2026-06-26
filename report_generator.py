"""
report_generator.py
Professional Report Generator
Creates CSV and Text Reports
"""

import csv
import os
from datetime import datetime


REPORT_FOLDER = "reports"

os.makedirs(REPORT_FOLDER, exist_ok=True)


def generate_timestamp():

    return datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )


def export_csv(host, scan_results):

    timestamp = generate_timestamp()

    filename = (
        f"{REPORT_FOLDER}/"
        f"scan_{timestamp}.csv"
    )

    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Host",
            "Port",
            "Service",
            "Status"
        ])

        for (
            port,
            service,
            status
        ) in scan_results:

            writer.writerow([
                host,
                port,
                service,
                status
            ])

    return filename


def export_text_report(
    host,
    scan_results
):

    timestamp = generate_timestamp()

    filename = (
        f"{REPORT_FOLDER}/"
        f"report_{timestamp}.txt"
    )

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(
            "=" * 50 + "\n"
        )

        file.write(
            "PORT SCANNER REPORT\n"
        )

        file.write(
            "=" * 50 + "\n\n"
        )

        file.write(
            f"Target Host : {host}\n"
        )

        file.write(
            f"Generated   : "
            f"{datetime.now()}\n\n"
        )

        file.write(
            "OPEN PORTS\n"
        )

        file.write(
            "-" * 50 + "\n"
        )

        if not scan_results:

            file.write(
                "No open ports found.\n"
            )

        else:

            for (
                port,
                service,
                status
            ) in scan_results:

                file.write(
                    f"Port: {port:<8}"
                    f"Service: {service:<20}"
                    f"Status: {status}\n"
                )

        file.write("\n")

        file.write(
            "=" * 50
        )

    return filename


def create_summary(
    host,
    scan_results
):

    summary = {
        "host": host,
        "total_open_ports":
        len(scan_results),
        "generated":
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    }

    return summary


if __name__ == "__main__":

    sample_data = [
        (22, "SSH", "OPEN"),
        (80, "HTTP", "OPEN"),
        (443, "HTTPS", "OPEN")
    ]

    csv_file = export_csv(
        "127.0.0.1",
        sample_data
    )

    txt_file = export_text_report(
        "127.0.0.1",
        sample_data
    )

    summary = create_summary(
        "127.0.0.1",
        sample_data
    )

    print(
        "CSV Report:",
        csv_file
    )

    print(
        "Text Report:",
        txt_file
    )

    print(
        "Summary:",
        summary
    )