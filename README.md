# Professional Port Scanner

## Overview

Professional Port Scanner is a Python-based desktop application designed for network security learning and authorized network assessment.

The application provides:

* Multi-threaded TCP port scanning
* Open port detection
* Service identification
* SQLite database storage
* Scan history logging
* CSV report generation
* Text report generation
* GUI-based interface using Tkinter

---

## Features

### Network Scanning

* TCP Port Scanning
* Multi-threaded scanning engine
* Common service detection
* Open port reporting

### Data Storage

* SQLite database integration
* Scan history storage
* Persistent records

### Reporting

* CSV export
* Text report export
* Timestamped reports

### User Interface

* Desktop GUI
* Progress tracking
* Result viewer
* Error handling

---

## Project Structure

PortScanner/

├── app.py

├── scanner.py

├── database.py

├── report_generator.py

├── settings.py

├── utils.py

├── requirements.txt

├── README.md

│

├── database/

│ └── scans.db

│

├── reports/

│

├── screenshots/

│

└── logs/

└── scanner.log

---

## Installation

### 1. Clone Repository

git clone https://github.com/yourusername/PortScanner.git

cd PortScanner

### 2. Create Virtual Environment

python -m venv venv

### 3. Activate Virtual Environment

Windows:

venv\Scripts\activate

Linux/Mac:

source venv/bin/activate

### 4. Install Dependencies

pip install -r requirements.txt

---

## Run Application

python app.py

---

## Usage

1. Enter target host or IP address.
2. Enter start port.
3. Enter end port.
4. Click "Start Scan".
5. View results.
6. Export reports if needed.

---

## Example

Host:

127.0.0.1

Start Port:

1

End Port:

1024

---

## Technologies Used

* Python
* Tkinter
* SQLite
* Socket Programming
* Multithreading
* CSV Handling

---

## Skills Demonstrated

* Cyber Security Fundamentals
* Network Programming
* Python Development
* Database Integration
* GUI Development
* Report Generation

---

## Educational Use

This project is intended for educational purposes and authorized security testing only. Always obtain permission before scanning any network or device.
