# Python Port Scanner

---

## Overview

The Python Port Scanner is a cybersecurity tool developed to scan open ports on a target system. It helps identify active services running on a host, which can be useful for security analysis, vulnerability assessment, and network diagnostics.

---

## Objective

To build a lightweight and efficient port scanning tool using Python that can identify open ports and assist in understanding potential security exposure in a network.

---

## Features

* Scan open ports on a target IP address
* Fast and efficient scanning
* Simple command-line interface
* Supports common TCP ports
* Displays open and closed port status

---

## Technology Stack

* Python 3
* Socket Programming

---

## How It Works

The scanner uses Python’s socket library to attempt connections to a range of ports on a target system. If a connection is successful, the port is marked as open; otherwise, it is considered closed.

---

## Project Structure

```id="pscan01"
Port-Scanner/
│── scanner.py
│── README.md
```

---

## How to Run

### Prerequisites

* Python 3 installed

### Steps

1. Clone or download the repository
2. Open terminal/command prompt
3. Navigate to the project folder
4. Run the script:

```bash
python scanner.py
```

5. Enter the target IP address when prompted

---

## Example Output

```
Scanning target: 192.168.1.1

Port 21: Closed  
Port 22: Open  
Port 80: Open  
Port 443: Open  
```

---

## Use Cases

* Network Security Analysis
* Vulnerability Assessment
* Learning Cybersecurity Basics
* Identifying open services on a system

---

## Limitations

* Only basic TCP scanning
* No service/version detection
* No stealth or advanced scanning techniques
* May be slower for large port ranges

---

## Future Enhancements

* Multi-threaded scanning for speed
* Service and version detection
* GUI-based interface
* Integration with vulnerability databases
* Support for UDP scanning

---

## Security & Ethical Use

This tool is intended for **educational purposes only**.
Do NOT use it on networks or systems without proper authorization.

---

## Academic Details

* Project Type: Cybersecurity Tool
* Course: B.Tech Cybersecurity
* University: GD Goenka University

---

## Author

**Nishu Adhana**

---

## Note

This project demonstrates basic concepts of networking and cybersecurity, particularly in understanding how port scanning works in real-world scenarios.
