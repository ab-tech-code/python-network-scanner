🛡️ Network Scanner

Advanced Python-Based Network Discovery and Port Scanning Tool

Developed by Abacha (@Ab-tech-code)

""Python" (https://img.shields.io/badge/Python-3.8%2B-blue.svg)" (https://www.python.org/)
""Nmap" (https://img.shields.io/badge/Powered%20By-Nmap-red.svg)" (https://nmap.org/)
""GUI" (https://img.shields.io/badge/Interface-Tkinter-green.svg)" (https://docs.python.org/3/library/tkinter.html)
""Platform" (https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey.svg)"

---

📌 Project Overview

Network Scanner is a Python-based desktop cybersecurity application designed to simplify network discovery, host identification, and port scanning using the Nmap network scanning engine.

The application combines Nmap's powerful network reconnaissance capabilities with a modern graphical user interface (GUI) built using Tkinter.

It enables users to discover active hosts within a specified network, identify open ports, detect running services, gather host information, and export scan reports through an easy-to-use interface.

Beyond basic network scanning, the application incorporates input validation, background scanning, real-time progress monitoring, scan cancellation, and structured report generation.

This project demonstrates the practical application of Python programming, network security concepts, and cybersecurity reconnaissance techniques.

✨ Key Features

1. Automatic Network Detection

- Automatically identifies the local machine's IP address.
- Detects and populates the corresponding local network subnet.
- Simplifies scanning of the local network.

2. Host Discovery (Ping Sweep)

- Uses Nmap's host discovery functionality.
- Identifies active devices within a specified IP address or subnet.
- Displays discovered host addresses.

3. Advanced Port Scanning

- Supports user-defined port ranges.
- Identifies open, closed, and filtered port states where reported by Nmap.
- Scans discovered live hosts automatically.

4. Service Identification

- Identifies services associated with discovered ports.
- Displays port numbers, protocols, service names, and port states.
- Helps users understand which network services are exposed.

5. Host Information and Detection

- Displays host IP addresses and hostnames.
- Identifies host availability.
- Supports additional host information gathering, including MAC address and operating system detection where supported by Nmap and the scanning environment.

6. Input Validation

- Validates IP addresses and subnet formats.
- Checks port range inputs before scanning.
- Provides helpful error messages for invalid inputs.
- Prevents unnecessary scans caused by incorrect configurations.

7. Background Scanning and Thread Safety

- Executes scanning operations in background threads.
- Keeps the graphical interface responsive during scanning.
- Uses safe GUI update handling to prevent cross-thread widget access issues.

8. Real-Time Progress Monitoring

- Provides visual feedback during scanning.
- Displays scanning status and completion messages.
- Keeps users informed about ongoing operations.

9. Scan Cancellation

- Provides the ability to stop an ongoing scan.
- Helps users manage long-running scanning operations.

10. Report Export

- Exports scan results into TXT format.
- Supports structured CSV report generation.
- Allows users to save scan reports for documentation, analysis, and future reference.

11. User-Friendly Graphical Interface

- Built with Python Tkinter.
- Provides dedicated input fields for target addresses and port ranges.
- Includes Start Scan, Clear, Export, and Cancel controls.
- Displays scan results in a scrollable output window.

---

🛠️ Technologies and Libraries

Technology| Purpose
Python| Core programming language
Nmap| Network discovery and port scanning engine
Python-nmap| Python interface for Nmap
Tkinter| Desktop graphical user interface
Socket| Network and local IP information
IPaddress| IP address and subnet calculations
Threading| Background scanning operations
CSV| Structured report generation
Queue| Safe communication between scanning threads and GUI
OS / System utilities| Supporting system-level operations

📋 System Requirements

Before installing the application, ensure your system has:

- Python 3.8 or later.
- Nmap installed and accessible through the system PATH.
- Python-nmap package.
- Tkinter support.
- Windows or Linux operating system.

Some scanning capabilities, particularly OS detection and MAC address discovery, may require administrator or root privileges and suitable network conditions.

🚀 Installation and Setup

Step 1: Clone the Repository

git clone https://github.com/YOUR-USERNAME/python-network-scanner.git

Step 2: Navigate to the Project Directory

cd python-network-scanner

Step 3: Install Nmap

Download Nmap from its official website:

https://nmap.org/download.html

After installation, verify that Nmap is accessible:

nmap --version

Step 4: Install Python Dependencies

Install the required Python package:

pip install -r requirements.txt

Step 5: Launch the Application

python network_scanner.py

---

📦 Dependencies

The project's "requirements.txt" should contain:

python-nmap

Note: Nmap must be installed separately. Python's built-in libraries, including Tkinter, socket, threading, ipaddress, csv, and queue, do not require separate pip installation in typical Python installations.

🖥️ Application Usage

Step 1: Launch the Application

Run the Python application to open the Network Scanner interface.

Step 2: Configure the Target

Enter the IP address or subnet you want to scan.

Example:

192.168.1.0/24

Step 3: Configure the Port Range

Enter the desired port range.

Example:

1-1000

Step 4: Start Scanning

Click the Start Scan button.

The application will:

1. Perform host discovery.
2. Identify active hosts.
3. Scan discovered hosts for the specified ports.
4. Identify associated services.
5. Display the results in the output window.

Step 5: Manage Scan Results

- Clear: Reset the interface and remove previous results.
- Export: Save scan reports in TXT or CSV format.
- Cancel: Stop an ongoing scan.

---

📊 Example Scan Results

The following is an illustrative example of the expected output:

============================================================
                 NETWORK SCANNER
============================================================

Target: 192.168.1.0/24

[+] Starting Host Discovery...

[+] Live Hosts Found: 2

------------------------------------------------------------
Host: 192.168.1.1
State: Up
Hostname: router.local

Protocol: TCP

Port       State       Service
------------------------------------------------------------
22         open        ssh
80         open        http
443        open        https

------------------------------------------------------------
Host: 192.168.1.5
State: Up

Protocol: TCP

Port       State       Service
------------------------------------------------------------
135        open        msrpc
445        open        microsoft-ds

------------------------------------------------------------

[+] Scan Completed Successfully.
============================================================

Actual results depend on the target network, scanning permissions, and available services.

📁 Project Structure

python-network-scanner/
│
├── network_scanner.py
│
├── requirements.txt
│
├── README.md
│
└── screenshots/
    └── application.png

🔐 Security and Ethical Usage

Network Scanner is developed for educational purposes, authorized network reconnaissance, and legitimate cybersecurity assessments.

Users must:

- Only scan networks and devices they own or have explicit permission to assess.
- Obtain proper authorization before conducting network scans.
- Respect applicable cybersecurity laws and regulations.
- Avoid using the application for unauthorized access or malicious activities.
- Use scanning capabilities responsibly.

Disclaimer: The developer does not encourage unauthorized network scanning or malicious activities. Users are solely responsible for ensuring that their use of this software complies with applicable laws and authorization requirements.

🎯 Learning Objectives

This project demonstrates practical knowledge and experience in:

- Network reconnaissance and discovery.
- IP addressing and subnetting.
- Host discovery using Nmap.
- TCP port scanning.
- Network service identification.
- Operating system detection.
- Python and Nmap integration.
- GUI development using Tkinter.
- Multithreading and thread-safe programming.
- Input validation and error handling.
- Network security fundamentals.
- Generating and exporting scan reports.

🔮 Future Improvements

Potential areas for further development include:

- Network topology visualization.
- Scan history and report management.
- Advanced service version detection.
- Network vulnerability assessment integration.
- More detailed graphical scan reports.
- Additional scanning configuration options.

👨‍💻 Author

Abacha (Ab-tech)

Cybersecurity Enthusiast | Python Developer | Full-Stack Web Developer

GitHub: https://github.com/YOUR-USERNAME

---

⭐ Support the Project

If you find this project useful, consider giving the repository a star ⭐.

Contributions, suggestions, and constructive feedback are welcome.

Built with Python. Powered by Nmap. Driven by curiosity. 🛡️