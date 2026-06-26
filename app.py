import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from scanner import PortScanner
from database import create_database
from report_generator import export_csv, export_text_report
from utils import (
    validate_ip,
    validate_hostname,
    validate_port_range
)

# Initialize database
create_database()

scanner = PortScanner()


class PortScannerGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Professional Port Scanner")
        self.root.geometry("900x650")

        self.create_widgets()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="Professional Port Scanner",
            font=("Arial", 18, "bold")
        )

        title.pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Label(
            frame,
            text="Host/IP:"
        ).grid(row=0, column=0, padx=5)

        self.host_entry = tk.Entry(
            frame,
            width=30
        )

        self.host_entry.grid(
            row=0,
            column=1
        )

        self.host_entry.insert(
            0,
            "127.0.0.1"
        )

        tk.Label(
            frame,
            text="Start Port:"
        ).grid(row=1, column=0)

        self.start_port = tk.Entry(
            frame,
            width=10
        )

        self.start_port.grid(
            row=1,
            column=1,
            sticky="w"
        )

        self.start_port.insert(
            0,
            "1"
        )

        tk.Label(
            frame,
            text="End Port:"
        ).grid(row=2, column=0)

        self.end_port = tk.Entry(
            frame,
            width=10
        )

        self.end_port.grid(
            row=2,
            column=1,
            sticky="w"
        )

        self.end_port.insert(
            0,
            "1024"
        )

        self.scan_button = tk.Button(
            self.root,
            text="Start Scan",
            command=self.start_scan,
            bg="green",
            fg="white"
        )

        self.scan_button.pack(
            pady=10
        )

        self.progress = ttk.Progressbar(
            self.root,
            orient="horizontal",
            length=500,
            mode="determinate"
        )

        self.progress.pack(
            pady=10
        )

        self.result_box = tk.Text(
            self.root,
            width=100,
            height=20
        )

        self.result_box.pack(
            pady=10
        )

        report_frame = tk.Frame(
            self.root
        )

        report_frame.pack(
            pady=10
        )

        csv_btn = tk.Button(
            report_frame,
            text="Export CSV",
            command=self.export_csv_report
        )

        csv_btn.grid(
            row=0,
            column=0,
            padx=5
        )

        txt_btn = tk.Button(
            report_frame,
            text="Export TXT",
            command=self.export_txt_report
        )

        txt_btn.grid(
            row=0,
            column=1,
            padx=5
        )

    def update_progress(
        self,
        current,
        total
    ):

        percent = (
            current / total
        ) * 100

        self.progress["value"] = percent

        self.root.update_idletasks()

    def start_scan(self):

        host = self.host_entry.get()

        try:

            start_port = int(
                self.start_port.get()
            )

            end_port = int(
                self.end_port.get()
            )

        except:

            messagebox.showerror(
                "Error",
                "Ports must be integers."
            )

            return

        if not (
            validate_ip(host)
            or
            validate_hostname(host)
        ):

            messagebox.showerror(
                "Error",
                "Invalid Host/IP"
            )

            return

        if not validate_port_range(
            start_port,
            end_port
        ):

            messagebox.showerror(
                "Error",
                "Invalid Port Range"
            )

            return

        self.result_box.delete(
            1.0,
            tk.END
        )

        self.progress["value"] = 0

        results = scanner.start_scan(
            host,
            start_port,
            end_port,
            self.update_progress
        )

        self.scan_results = results
        self.current_host = host

        if not results:

            self.result_box.insert(
                tk.END,
                "No open ports found.\n"
            )

            return

        self.result_box.insert(
            tk.END,
            f"Open Ports Found: "
            f"{len(results)}\n\n"
        )

        for (
            port,
            service,
            status
        ) in results:

            self.result_box.insert(
                tk.END,
                f"Port: {port:<6}"
                f"Service: {service:<15}"
                f"Status: {status}\n"
            )

        messagebox.showinfo(
            "Scan Complete",
            "Port scan completed successfully."
        )

    def export_csv_report(self):

        if not hasattr(
            self,
            "scan_results"
        ):

            messagebox.showwarning(
                "Warning",
                "Run a scan first."
            )

            return

        filename = export_csv(
            self.current_host,
            self.scan_results
        )

        messagebox.showinfo(
            "Saved",
            f"CSV Report Saved:\n{filename}"
        )

    def export_txt_report(self):

        if not hasattr(
            self,
            "scan_results"
        ):

            messagebox.showwarning(
                "Warning",
                "Run a scan first."
            )

            return

        filename = export_text_report(
            self.current_host,
            self.scan_results
        )

        messagebox.showinfo(
            "Saved",
            f"TXT Report Saved:\n{filename}"
        )


if __name__ == "__main__":

    root = tk.Tk()

    app = PortScannerGUI(root)

    root.mainloop()