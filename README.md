# Network Troubleshooting Toolkit

## Overview

The Network Troubleshooting Toolkit is a web-based diagnostic application developed using Python and Flask. It is designed to help users identify and analyze common network issues such as connectivity problems, DNS resolution errors, and routing paths.

This project reflects real-world tasks performed by IT support engineers and system administrators.

---

## Features

* Ping test to verify network connectivity
* DNS lookup to resolve domain names into IP addresses
* Traceroute to analyze the path taken by network packets
* Logging system to store results for future reference
* Basic issue detection for connectivity problems
* Web-based interface for ease of use

---

## Technology Stack

* Backend: Python
* Framework: Flask
* Modules: subprocess, socket, platform
* Frontend: HTML, CSS

---

## Project Structure

```bash
network-toolkit/
│
├── app.py
├── requirements.txt
│
├── tools/
│   ├── ping.py
│   ├── dns.py
│   ├── traceroute.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── logs/
    └── network.log
```

---

## Installation and Setup

1. Clone the repository

```bash
git clone https://github.com/your-username/network-toolkit.git
cd network-toolkit
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
python app.py
```

4. Open in browser

```
http://127.0.0.1:5000/
```

---

## Use Cases

* Diagnosing internet connectivity issues
* Verifying whether a host is reachable
* Identifying DNS resolution failures
* Analyzing network routing paths
* Supporting IT helpdesk troubleshooting tasks

---

## Learning Outcomes

* Understanding of network diagnostic tools such as ping, DNS, and traceroute
* Practical experience with system-level commands
* Development of web applications using Flask
* Implementation of logging and debugging techniques

---

## Future Enhancements

* Graphical visualization of network latency
* User authentication system
* Remote monitoring capability
* Email alerts for failures
* Improved user interface

---

## License

This project is intended for educational purposes and is open for use and modification.
