#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════╗
║              PX NETWORK TOOLKIT  v1.0.0                   ║
║         Network Diagnostics & System Admin Tool           ║
║                  Developer: pxdbg                         ║
╚═══════════════════════════════════════════════════════════╝

A clean, safe, and educational network diagnostic toolkit.
For system administrators, developers, and networking students.

Author  : pxdbg
GitHub  : https://github.com/Amar
License : MIT
"""

import os
import sys
import socket
import platform
import subprocess
import datetime
import urllib.request
import urllib.error
import dns.resolver          # pip install dnspython
from colorama import init, Fore, Back, Style  # pip install colorama

# ─── Initialize colorama for cross-platform color support ───────────────────
init(autoreset=True)

# ─── Color shortcuts ─────────────────────────────────────────────────────────
C   = Fore.CYAN
G   = Fore.GREEN
R   = Fore.RED
Y   = Fore.YELLOW
W   = Fore.WHITE
M   = Fore.MAGENTA
DIM = Style.DIM
B   = Style.BRIGHT
RST = Style.RESET_ALL

# ─── Log file path ────────────────────────────────────────────────────────────
LOG_DIR  = os.path.join(os.path.dirname(__file__), "logs")
LOG_FILE = os.path.join(LOG_DIR, "scan_results.txt")

os.makedirs(LOG_DIR, exist_ok=True)


# ══════════════════════════════════════════════════════════════════════════════
#  UTILITY FUNCTIONS
# ══════════════════════════════════════════════════════════════════════════════

def clear_screen():
    """Clear terminal screen on both Windows and Linux."""
    os.system("cls" if platform.system() == "Windows" else "clear")


def divider(char="─", width=58, color=Fore.CYAN):
    """Print a styled divider line."""
    print(color + char * width + RST)


def log_result(title: str, content: str):
    """
    Append a timestamped result block to the log file.
    Creates the file if it doesn't exist.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"\n{'='*60}\n"
        f"[{timestamp}]  {title}\n"
        f"{'='*60}\n"
        f"{content}\n"
    )
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(entry)
    print(G + f"\n  ✔  Result saved to: {LOG_FILE}" + RST)


def prompt_save(title: str, content: str):
    """Ask the user if they want to save this result."""
    choice = input(Y + "\n  Save result to log? (y/n): " + RST).strip().lower()
    if choice == "y":
        log_result(title, content)


def pause():
    """Wait for the user to press Enter."""
    input(DIM + "\n  Press Enter to return to menu..." + RST)


def validate_hostname(host: str) -> bool:
    """Basic validation — rejects empty strings and obvious bad input."""
    return bool(host) and " " not in host and len(host) <= 253


def validate_port(port_str: str):
    """
    Validate a port number string.
    Returns the integer port on success, or None on failure.
    """
    try:
        port = int(port_str)
        if 1 <= port <= 65535:
            return port
    except ValueError:
        pass
    return None


# ══════════════════════════════════════════════════════════════════════════════
#  BANNER & MENU
# ══════════════════════════════════════════════════════════════════════════════

def print_banner():
    """Display the ASCII art banner."""
    clear_screen()
    print(C + B + r"""
  ██████╗ ██╗  ██╗    ███╗   ██╗███████╗████████╗
  ██╔══██╗╚██╗██╔╝    ████╗  ██║██╔════╝╚══██╔══╝
  ██████╔╝ ╚███╔╝     ██╔██╗ ██║█████╗     ██║
  ██╔═══╝  ██╔██╗     ██║╚██╗██║██╔══╝     ██║
  ██║     ██╔╝ ██╗    ██║ ╚████║███████╗   ██║
  ╚═╝     ╚═╝  ╚═╝    ╚═╝  ╚═══╝╚══════╝   ╚═╝
    """ + RST)
    print(C + "  " + "─"*54)
    print(W + B + "       PX NETWORK TOOLKIT  ·  v1.0.0")
    print(DIM + W + "       Network Diagnostics & System Admin Tool")
    print(DIM + W + "       Developer: pxdbg  |  github.com/Amar")
    print(C + "  " + "─"*54 + RST)


def print_menu():
    """Display the main menu."""
    print(C + "\n  ┌─────────────────────────────────────────┐")
    print(C + "  │" + W + B + "           MAIN MENU                     " + C + "│")
    print(C + "  ├─────────────────────────────────────────┤")
    options = [
        ("1", "Website / IP Checker"),
        ("2", "DNS Lookup"),
        ("3", "Ping Host"),
        ("4", "Port Checker"),
        ("5", "HTTP Status Checker"),
        ("6", "Local Network Info"),
        ("7", "View Saved Logs"),
        ("0", "Exit"),
    ]
    for key, label in options:
        print(C + "  │  " + G + B + f"[{key}]" + W + f"  {label:<34}" + C + "│")
    print(C + "  └─────────────────────────────────────────┘" + RST)


# ══════════════════════════════════════════════════════════════════════════════
#  FEATURE 1 — WEBSITE / IP CHECKER
# ══════════════════════════════════════════════════════════════════════════════

def website_ip_checker():
    """
    Resolve a hostname to its IP address(es).
    Displays all returned A-records and flags private/loopback IPs.
    """
    print_banner()
    divider()
    print(C + B + "  [1]  WEBSITE / IP CHECKER" + RST)
    divider()

    host = input(Y + "\n  Enter hostname or domain (e.g. google.com): " + RST).strip()

    if not validate_hostname(host):
        print(R + "\n  ✘  Invalid hostname entered." + RST)
        pause()
        return

    print(DIM + f"\n  Resolving {host} ..." + RST)
    result_lines = []

    try:
        addr_info = socket.getaddrinfo(host, None)
        ips = sorted({info[4][0] for info in addr_info})  # unique IPs

        print(G + f"\n  ✔  Resolved {host}  →  {len(ips)} address(es) found\n" + RST)
        divider("·")

        for ip in ips:
            tag = ""
            if ip.startswith("127.") or ip == "::1":
                tag = Y + "  [loopback]" + RST
            elif ip.startswith(("10.", "192.168.", "172.")):
                tag = Y + "  [private]" + RST

            line = f"  IP  ›  {ip}{tag}"
            print(W + line + RST)
            result_lines.append(f"IP: {ip}")

    except socket.gaierror as e:
        msg = f"  ✘  Could not resolve '{host}': {e}"
        print(R + msg + RST)
        result_lines.append(msg)

    content = f"Host: {host}\n" + "\n".join(result_lines)
    prompt_save("Website/IP Checker", content)
    pause()


# ══════════════════════════════════════════════════════════════════════════════
#  FEATURE 2 — DNS LOOKUP
# ══════════════════════════════════════════════════════════════════════════════

def dns_lookup():
    """
    Perform DNS lookups for common record types:
    A, AAAA, MX, NS, TXT, CNAME.
    """
    print_banner()
    divider()
    print(C + B + "  [2]  DNS LOOKUP" + RST)
    divider()

    host = input(Y + "\n  Enter domain (e.g. example.com): " + RST).strip()

    if not validate_hostname(host):
        print(R + "\n  ✘  Invalid domain entered." + RST)
        pause()
        return

    record_types = ["A", "AAAA", "MX", "NS", "TXT", "CNAME"]
    result_lines = [f"Domain: {host}"]

    print()
    divider("·")

    for rtype in record_types:
        try:
            answers = dns.resolver.resolve(host, rtype, raise_on_no_answer=False)
            records = [str(r) for r in answers]
            if records:
                print(G + f"\n  {rtype:<6}" + W + "  records:")
                for rec in records:
                    print(DIM + f"    › {rec}" + RST)
                    result_lines.append(f"  {rtype}: {rec}")
        except dns.resolver.NXDOMAIN:
            print(R + f"\n  {rtype:<6}" + DIM + "  Domain does not exist." + RST)
            result_lines.append(f"  {rtype}: NXDOMAIN")
            break
        except dns.resolver.NoAnswer:
            print(DIM + f"\n  {rtype:<6}  No records found." + RST)
        except dns.exception.DNSException as e:
            print(R + f"\n  {rtype:<6}  Error: {e}" + RST)

    divider("·")
    content = "\n".join(result_lines)
    prompt_save("DNS Lookup", content)
    pause()


# ══════════════════════════════════════════════════════════════════════════════
#  FEATURE 3 — PING HOST
# ══════════════════════════════════════════════════════════════════════════════

def ping_host():
    """
    Send ICMP ping packets to a host using the OS ping command.
    Works on both Windows and Linux/macOS.
    """
    print_banner()
    divider()
    print(C + B + "  [3]  PING HOST" + RST)
    divider()

    host = input(Y + "\n  Enter hostname or IP to ping: " + RST).strip()

    if not validate_hostname(host):
        print(R + "\n  ✘  Invalid hostname entered." + RST)
        pause()
        return

    count_input = input(Y + "  Number of pings (default 4): " + RST).strip()
    count = int(count_input) if count_input.isdigit() and 1 <= int(count_input) <= 20 else 4

    # Build OS-appropriate ping command
    if platform.system() == "Windows":
        cmd = ["ping", "-n", str(count), host]
    else:
        cmd = ["ping", "-c", str(count), host]

    print(DIM + f"\n  Pinging {host} ({count} packets)...\n" + RST)
    divider("·")

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        output = result.stdout or result.stderr

        # Color-code each line
        for line in output.splitlines():
            if any(k in line.lower() for k in ["unreachable", "failed", "error", "loss"]):
                print(R + "  " + line + RST)
            elif any(k in line.lower() for k in ["reply", "bytes", "ttl", "time"]):
                print(G + "  " + line + RST)
            else:
                print(DIM + "  " + line + RST)

        divider("·")
        status = "SUCCESS" if result.returncode == 0 else "FAILED / HOST UNREACHABLE"
        color  = G if result.returncode == 0 else R
        print(color + B + f"\n  Status: {status}" + RST)

        content = f"Host: {host}\nPackets: {count}\nStatus: {status}\n\n{output}"

    except subprocess.TimeoutExpired:
        content = f"Host: {host}\nStatus: TIMEOUT"
        print(R + "\n  ✘  Ping timed out." + RST)
    except FileNotFoundError:
        content = f"Host: {host}\nStatus: ERROR — ping command not found"
        print(R + "\n  ✘  'ping' command not found on this system." + RST)

    prompt_save("Ping Host", content)
    pause()


# ══════════════════════════════════════════════════════════════════════════════
#  FEATURE 4 — PORT CHECKER
# ══════════════════════════════════════════════════════════════════════════════

# Common ports and their services — for informational display only
WELL_KNOWN_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
    443: "HTTPS", 3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL",
    6379: "Redis", 8080: "HTTP-Alt", 8443: "HTTPS-Alt", 27017: "MongoDB",
}


def port_checker():
    """
    Check whether a specific TCP port is open on a remote host.
    Uses a non-blocking socket with a 5-second timeout.
    """
    print_banner()
    divider()
    print(C + B + "  [4]  PORT CHECKER" + RST)
    divider()

    host = input(Y + "\n  Enter hostname or IP: " + RST).strip()
    port_str = input(Y + "  Enter port number (1–65535): " + RST).strip()

    if not validate_hostname(host):
        print(R + "\n  ✘  Invalid hostname." + RST)
        pause()
        return

    port = validate_port(port_str)
    if port is None:
        print(R + "\n  ✘  Invalid port number. Must be between 1 and 65535." + RST)
        pause()
        return

    service = WELL_KNOWN_PORTS.get(port, "Unknown Service")
    print(DIM + f"\n  Checking {host}:{port}  ({service}) ..." + RST)

    status = ""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        code = sock.connect_ex((host, port))
        sock.close()

        divider("·")
        if code == 0:
            status = "OPEN"
            print(G + B + f"\n  ✔  Port {port} ({service}) is OPEN on {host}" + RST)
            print(DIM + "     The host is accepting connections on this port." + RST)
        else:
            status = "CLOSED / FILTERED"
            print(R + B + f"\n  ✘  Port {port} ({service}) is CLOSED / FILTERED on {host}" + RST)
            print(DIM + "     No response received — port may be blocked by firewall." + RST)

    except socket.gaierror:
        status = "DNS RESOLUTION FAILED"
        print(R + f"\n  ✘  Could not resolve hostname: {host}" + RST)
    except socket.timeout:
        status = "TIMEOUT"
        print(Y + f"\n  ⚠  Connection timed out for {host}:{port}" + RST)
    except OSError as e:
        status = f"ERROR: {e}"
        print(R + f"\n  ✘  Socket error: {e}" + RST)

    content = f"Host: {host}\nPort: {port}\nService: {service}\nStatus: {status}"
    prompt_save("Port Checker", content)
    pause()


# ══════════════════════════════════════════════════════════════════════════════
#  FEATURE 5 — HTTP STATUS CHECKER
# ══════════════════════════════════════════════════════════════════════════════

# HTTP status code descriptions
HTTP_STATUS = {
    200: ("OK", G), 201: ("Created", G), 204: ("No Content", G),
    301: ("Moved Permanently", Y), 302: ("Found (Redirect)", Y),
    304: ("Not Modified", Y), 400: ("Bad Request", R),
    401: ("Unauthorized", R), 403: ("Forbidden", R),
    404: ("Not Found", R), 405: ("Method Not Allowed", R),
    429: ("Too Many Requests", Y), 500: ("Internal Server Error", R),
    502: ("Bad Gateway", R), 503: ("Service Unavailable", R),
    504: ("Gateway Timeout", R),
}


def http_status_checker():
    """
    Send an HTTP HEAD request to a URL and display:
    - HTTP status code and description
    - Server header
    - Content-Type
    - Response time (approximate)
    """
    print_banner()
    divider()
    print(C + B + "  [5]  HTTP STATUS CHECKER" + RST)
    divider()

    url = input(Y + "\n  Enter URL (e.g. https://example.com): " + RST).strip()

    # Auto-prepend https:// if missing
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
        print(DIM + f"  (Auto-added prefix → {url})" + RST)

    print(DIM + f"\n  Sending HEAD request to {url} ..." + RST)
    divider("·")

    result_lines = [f"URL: {url}"]

    try:
        req = urllib.request.Request(url, method="HEAD")
        req.add_header("User-Agent", "PXNetworkToolkit/1.0 (Educational Diagnostics)")

        start = datetime.datetime.now()
        with urllib.request.urlopen(req, timeout=10) as response:
            elapsed = (datetime.datetime.now() - start).total_seconds() * 1000

            code        = response.status
            desc, color = HTTP_STATUS.get(code, ("Unknown", W))
            server      = response.headers.get("Server", "N/A")
            content_type = response.headers.get("Content-Type", "N/A")
            x_powered   = response.headers.get("X-Powered-By", "N/A")

            print(color + B + f"\n  Status  ›  {code}  {desc}" + RST)
            print(W      + f"  Time    ›  {elapsed:.1f} ms")
            print(W      + f"  Server  ›  {server}")
            print(W      + f"  Type    ›  {content_type}")
            if x_powered != "N/A":
                print(W  + f"  Powered ›  {x_powered}")

            result_lines += [
                f"Status: {code} {desc}",
                f"Response time: {elapsed:.1f} ms",
                f"Server: {server}",
                f"Content-Type: {content_type}",
            ]

    except urllib.error.HTTPError as e:
        code        = e.code
        desc, color = HTTP_STATUS.get(code, ("HTTP Error", R))
        msg = f"HTTP {code}: {desc}"
        print(color + B + f"\n  ✘  {msg}" + RST)
        result_lines.append(msg)

    except urllib.error.URLError as e:
        msg = f"Connection failed: {e.reason}"
        print(R + f"\n  ✘  {msg}" + RST)
        result_lines.append(msg)

    except Exception as e:
        msg = f"Unexpected error: {e}"
        print(R + f"\n  ✘  {msg}" + RST)
        result_lines.append(msg)

    content = "\n".join(result_lines)
    prompt_save("HTTP Status Checker", content)
    pause()


# ══════════════════════════════════════════════════════════════════════════════
#  FEATURE 6 — LOCAL NETWORK INFO
# ══════════════════════════════════════════════════════════════════════════════

def local_network_info():
    """
    Display local system network information:
    - Hostname
    - Local IP(s)
    - External IP (via public DNS)
    - Default gateway (platform-dependent)
    - OS / architecture
    """
    print_banner()
    divider()
    print(C + B + "  [6]  LOCAL NETWORK INFO" + RST)
    divider()

    result_lines = []

    # ── Hostname ──────────────────────────────────────────────
    hostname = socket.gethostname()
    print(G + f"\n  Hostname     ›  " + W + hostname)
    result_lines.append(f"Hostname: {hostname}")

    # ── OS / Platform ─────────────────────────────────────────
    os_info = f"{platform.system()} {platform.release()} ({platform.machine()})"
    print(G +  "  OS           ›  " + W + os_info)
    result_lines.append(f"OS: {os_info}")

    # ── Python version ────────────────────────────────────────
    py_ver = platform.python_version()
    print(G +  "  Python       ›  " + W + py_ver)
    result_lines.append(f"Python: {py_ver}")

    divider("·")

    # ── Local IP addresses ────────────────────────────────────
    print(G + "\n  Local IPs:")
    result_lines.append("\nLocal IPs:")
    try:
        # Gets all IPs bound to the hostname
        all_ips = socket.getaddrinfo(hostname, None)
        seen = set()
        for info in all_ips:
            ip = info[4][0]
            if ip not in seen and not ip.startswith("::"):
                seen.add(ip)
                print(W + DIM + f"    › {ip}")
                result_lines.append(f"  {ip}")
    except socket.gaierror:
        # Fallback method
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            print(W + DIM + f"    › {ip}")
            result_lines.append(f"  {ip}")
        except Exception:
            print(R + "    › Could not determine local IP")

    # ── External / Public IP ──────────────────────────────────
    divider("·")
    print(G + "\n  External IP  ›  " + RST, end="")
    result_lines.append("\nExternal IP:")
    try:
        # Use Google's public DNS to find our outbound IP
        with urllib.request.urlopen(
            "https://api.ipify.org", timeout=6
        ) as resp:
            ext_ip = resp.read().decode("utf-8").strip()
            print(W + ext_ip + RST)
            result_lines.append(f"  {ext_ip}")
    except Exception:
        print(Y + "  Could not retrieve (check internet connection)" + RST)
        result_lines.append("  Unavailable")

    # ── Default Gateway ───────────────────────────────────────
    divider("·")
    print(G + "\n  Default Gateway:")
    result_lines.append("\nDefault Gateway:")
    try:
        if platform.system() == "Windows":
            cmd = ["ipconfig"]
            keyword = "Default Gateway"
        else:
            cmd = ["ip", "route", "show", "default"]
            keyword = "via"

        out = subprocess.run(cmd, capture_output=True, text=True, timeout=5).stdout
        for line in out.splitlines():
            if keyword.lower() in line.lower() and any(c.isdigit() for c in line):
                gw = line.strip()
                print(W + DIM + f"    › {gw}" + RST)
                result_lines.append(f"  {gw}")

    except Exception as e:
        print(DIM + f"    › Could not retrieve: {e}" + RST)

    content = "\n".join(result_lines)
    prompt_save("Local Network Info", content)
    pause()


# ══════════════════════════════════════════════════════════════════════════════
#  FEATURE 7 — VIEW SAVED LOGS
# ══════════════════════════════════════════════════════════════════════════════

def view_logs():
    """Display the contents of the saved log file in the terminal."""
    print_banner()
    divider()
    print(C + B + "  [7]  SAVED LOGS" + RST)
    divider()

    if not os.path.exists(LOG_FILE) or os.path.getsize(LOG_FILE) == 0:
        print(Y + "\n  No logs found yet. Run some checks first!" + RST)
        pause()
        return

    print(DIM + f"\n  Log file: {LOG_FILE}\n" + RST)

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    for line in lines:
        stripped = line.rstrip()
        if stripped.startswith("="):
            print(C + stripped + RST)
        elif stripped.startswith("["):
            print(Y + stripped + RST)
        elif "ERROR" in stripped.upper() or "FAILED" in stripped.upper():
            print(R + stripped + RST)
        elif "OPEN" in stripped.upper() or "OK" in stripped.upper() or "SUCCESS" in stripped.upper():
            print(G + stripped + RST)
        else:
            print(W + DIM + stripped + RST)

    # Offer to clear logs
    divider("·")
    choice = input(Y + "\n  Clear all logs? (y/n): " + RST).strip().lower()
    if choice == "y":
        with open(LOG_FILE, "w") as f:
            f.write("")
        print(G + "  ✔  Logs cleared." + RST)

    pause()


# ══════════════════════════════════════════════════════════════════════════════
#  MAIN LOOP
# ══════════════════════════════════════════════════════════════════════════════

def main():
    """Entry point — display menu and route to the selected feature."""
    menu_map = {
        "1": website_ip_checker,
        "2": dns_lookup,
        "3": ping_host,
        "4": port_checker,
        "5": http_status_checker,
        "6": local_network_info,
        "7": view_logs,
    }

    while True:
        print_banner()
        print_menu()

        choice = input(C + "\n  Enter option " + G + B + "[0-7]" + C + " › " + RST).strip()

        if choice == "0":
            print_banner()
            print(G + B + "\n  Thank you for using PX Network Toolkit.")
            print(DIM + "  Stay curious. Stay ethical.\n" + RST)
            sys.exit(0)
        elif choice in menu_map:
            menu_map[choice]()
        else:
            print(R + "\n  ✘  Invalid option. Please enter a number between 0 and 7." + RST)
            import time; time.sleep(1.2)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(Y + "\n\n  Interrupted. Goodbye.\n" + RST)
        sys.exit(0)
