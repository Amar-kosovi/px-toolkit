<div align="center">

```
  ██████╗ ██╗  ██╗    ███╗   ██╗███████╗████████╗
  ██╔══██╗╚██╗██╔╝    ████╗  ██║██╔════╝╚══██╔══╝
  ██████╔╝ ╚███╔╝     ██╔██╗ ██║█████╗     ██║
  ██╔═══╝  ██╔██╗     ██║╚██╗██║██╔══╝     ██║
  ██║     ██╔╝ ██╗    ██║ ╚████║███████╗   ██║
  ╚═╝     ╚═╝  ╚═╝    ╚═╝  ╚═══╝╚══════╝   ╚═╝
```

# PX Network Toolkit

**A clean, professional network diagnostics tool for sysadmins & developers**

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-0078D6?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/Amar/px-network-toolkit)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Networking](https://img.shields.io/badge/Networking-Diagnostics-00BFFF?style=for-the-badge&logo=cisco&logoColor=white)](https://github.com/Amar/px-network-toolkit)
[![Educational](https://img.shields.io/badge/Purpose-Educational-blueviolet?style=for-the-badge)](https://github.com/Amar/px-network-toolkit)

</div>

---

## 📖 About

**PX Network Toolkit** is a terminal-based Python utility designed for network diagnostics, server health checks, and DNS analysis. Built for system administrators, developers, students, and Discord community managers who need reliable, fast network insight from the command line.

> ⚠️ **Ethical Use Only** — This tool is built exclusively for legitimate diagnostic and educational purposes. No malicious features are included or planned.

---

## ✨ Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | 🌐 **Website / IP Checker** | Resolve any hostname to its IP addresses |
| 2 | 🔍 **DNS Lookup** | Query A, AAAA, MX, NS, TXT, CNAME records |
| 3 | 📡 **Ping Host** | ICMP ping with colored live output |
| 4 | 🔓 **Port Checker** | Test if a specific TCP port is open or closed |
| 5 | 🌍 **HTTP Status Checker** | Check response codes, server headers, timing |
| 6 | 💻 **Local Network Info** | Display local IPs, hostname, gateway, external IP |
| 7 | 💾 **Save Logs** | Export all results to a timestamped `.txt` log |

**Additional highlights:**
- 🎨 Colored terminal output (via `colorama`) — works on Windows & Linux
- 🛡️ Full error handling for bad domains, ports, and timeouts
- 📁 Results saved to `logs/scan_results.txt`
- 🖥️ Cross-platform: Windows PowerShell, CMD, Linux/macOS terminal

---

## 📁 Project Structure

```
px-network-toolkit/
│
├── toolkit.py           ← Main script (run this)
├── requirements.txt     ← Python dependencies
├── .gitignore           ← Git ignore rules
├── README.md            ← This file
│
└── logs/
    └── scan_results.txt ← Auto-generated log output
```

---

## ⚙️ Installation

### Prerequisites
- Python 3.8 or higher → [python.org/downloads](https://www.python.org/downloads/)
- `pip` (included with Python)

---

### 🪟 Windows (PowerShell)

```powershell
# 1. Clone the repository
git clone https://github.com/Amar/px-network-toolkit.git
cd px-network-toolkit

# 2. (Recommended) Create a virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the toolkit
python toolkit.py
```

> If you get a PowerShell execution policy error, run:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

---

### 🐧 Linux / macOS (Terminal)

```bash
# 1. Clone the repository
git clone https://github.com/Amar/px-network-toolkit.git
cd px-network-toolkit

# 2. (Recommended) Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the toolkit
python3 toolkit.py
```

---

## 🚀 Usage Examples

### Example 1 — DNS Lookup for a domain
```
Enter option [0-7] › 2
Enter domain: github.com

  A       records:
    › 140.82.112.4

  AAAA    No records found.

  MX      records:
    › 10 aspmx.l.google.com.
    › 20 alt1.aspmx.l.google.com.

  NS      records:
    › ns-1707.awsdns-21.co.uk.
    › ns-421.awsdns-52.com.
```

### Example 2 — Port Check
```
Enter hostname or IP: example.com
Enter port number: 443

  ✔  Port 443 (HTTPS) is OPEN on example.com
     The host is accepting connections on this port.
```

### Example 3 — HTTP Status
```
Enter URL: https://google.com

  Status  ›  200  OK
  Time    ›  142.3 ms
  Server  ›  gws
  Type    ›  text/html; charset=UTF-8
```

---

## 📋 Log File Example

Results are saved automatically (when you choose to) to `logs/scan_results.txt`:

```
============================================================
[2025-01-15 14:32:07]  Port Checker
============================================================
Host: example.com
Port: 443
Service: HTTPS
Status: OPEN
```

---

## 🛡️ Legal & Ethical Notice

This tool is intended **only** for:
- ✅ Diagnosing your own servers and networks
- ✅ Educational and learning purposes
- ✅ System administration and DevOps tasks
- ✅ Checking community/Discord server connectivity

**Never use this tool on systems you do not own or have explicit permission to test.**

---

## 🧰 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `colorama` | ≥ 0.4.6 | Cross-platform terminal colors |
| `dnspython` | ≥ 2.4.2 | DNS record lookups |

All other modules (`socket`, `subprocess`, `platform`, `urllib`) are part of the Python standard library.

---

## 👤 Author

**pxdbg**
- GitHub: [@Amar](https://github.com/Amar)

---

## 📄 License

This project is licensed under the **MIT License** — free for personal and commercial use.

---

<div align="center">

*Made with Python · For the community · Stay ethical.*

</div>
