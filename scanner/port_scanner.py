import socket
import threading
from datetime import datetime

print("-" * 50)
print("Simple Python Port Scanner")
print("-" * 50)

target = input("Enter target IP or domain: ")
start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

print(f"\nScanning target {target}")
print("Scanning started at:", datetime.now())
print("-" * 50)

# Common risky ports
risky_ports = {
    20: ("FTP-Data", "HIGH RISK"),
    21: ("FTP", "HIGH RISK"),
    22: ("SSH", "LOW RISK"),
    23: ("Telnet", "HIGH RISK"),
    25: ("SMTP", "MEDIUM RISK"),
    53: ("DNS", "LOW RISK"),
    67: ("DHCP", "LOW RISK"),
    68: ("DHCP", "LOW RISK"),
    69: ("TFTP", "HIGH RISK"),
    80: ("HTTP", "MEDIUM RISK"),
    110: ("POP3", "MEDIUM RISK"),
    119: ("NNTP", "LOW RISK"),
    123: ("NTP", "LOW RISK"),
    135: ("RPC", "HIGH RISK"),
    137: ("NetBIOS", "HIGH RISK"),
    138: ("NetBIOS", "HIGH RISK"),
    139: ("NetBIOS", "HIGH RISK"),
    143: ("IMAP", "MEDIUM RISK"),
    161: ("SNMP", "HIGH RISK"),
    179: ("BGP", "LOW RISK"),
    389: ("LDAP", "MEDIUM RISK"),
    443: ("HTTPS", "LOW RISK"),
    445: ("SMB", "HIGH RISK"),
    465: ("SMTPS", "LOW RISK"),
    500: ("ISAKMP", "LOW RISK"),
    514: ("Syslog", "MEDIUM RISK"),
    515: ("LPD", "MEDIUM RISK"),
    520: ("RIP", "LOW RISK"),
    587: ("SMTP Submission", "MEDIUM RISK"),
    636: ("LDAPS", "LOW RISK"),
    989: ("FTPS", "LOW RISK"),
    990: ("FTPS", "LOW RISK"),
    993: ("IMAPS", "LOW RISK"),
    995: ("POP3S", "LOW RISK"),
    1433: ("MSSQL", "HIGH RISK"),
    1521: ("Oracle DB", "HIGH RISK"),
    1723: ("PPTP", "MEDIUM RISK"),
    1883: ("MQTT", "MEDIUM RISK"),
    2049: ("NFS", "HIGH RISK"),
    2082: ("cPanel", "HIGH RISK"),
    2083: ("cPanel SSL", "MEDIUM RISK"),
    2181: ("Zookeeper", "HIGH RISK"),
    2222: ("SSH Alt", "MEDIUM RISK"),
    2375: ("Docker", "HIGH RISK"),
    2483: ("Oracle DB SSL", "MEDIUM RISK"),
    2484: ("Oracle DB SSL", "MEDIUM RISK"),
    3000: ("Dev Server", "MEDIUM RISK"),
    3306: ("MySQL", "HIGH RISK"),
    3389: ("RDP", "HIGH RISK"),
    3690: ("Subversion", "MEDIUM RISK"),
    4444: ("Metasploit", "HIGH RISK"),
    4567: ("Ruby", "LOW RISK"),
    5000: ("Flask", "MEDIUM RISK"),
    5432: ("PostgreSQL", "HIGH RISK"),
    5601: ("Kibana", "MEDIUM RISK"),
    5672: ("RabbitMQ", "MEDIUM RISK"),
    5900: ("VNC", "HIGH RISK"),
    5985: ("WinRM", "HIGH RISK"),
    6379: ("Redis", "HIGH RISK"),
    6667: ("IRC", "HIGH RISK"),
    7001: ("WebLogic", "HIGH RISK"),
    7002: ("WebLogic SSL", "MEDIUM RISK"),
    8000: ("HTTP-Alt", "MEDIUM RISK"),
    8008: ("HTTP Alt", "MEDIUM RISK"),
    8080: ("HTTP Proxy", "MEDIUM RISK"),
    8081: ("HTTP Alt", "MEDIUM RISK"),
    8443: ("HTTPS Alt", "LOW RISK"),
    9000: ("SonarQube", "MEDIUM RISK"),
    9042: ("Cassandra", "HIGH RISK"),
    9092: ("Kafka", "MEDIUM RISK"),
    9200: ("Elasticsearch", "HIGH RISK"),
    9418: ("Git", "MEDIUM RISK"),
    27017: ("MongoDB", "HIGH RISK")
}

open_ports = []

def scan_port(port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        result = sock.connect_ex((target, port))
        
        if result == 0:
            service, risk = risky_ports.get(port, ("Unknown", "Unknown Risk"))
            print(f"Port {port} OPEN - {service} - {risk}")
            open_ports.append(port)

        sock.close()
    except:
        pass

threads = []

for port in range(start_port, end_port + 1):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("\nScanning completed at:", datetime.now())

# Risk Analysis
print("\n--- Risk Analysis ---")
for port in open_ports:
    if port in risky_ports:
        print(f"Warning: Port {port} ({risky_ports[port]}) may be a security risk if not secured.")

# Save results
with open("scan_results.txt", "a") as file:
    file.write("\n========== Scan Report ==========\n")
    file.write(f"Date & Time : {datetime.now()}\n")
    file.write(f"Target      : {target}\n")
    file.write(f"Port Range  : {start_port} - {end_port}\n")
    file.write(f"Open Ports  : {open_ports}\n")
    file.write("=================================\n")

print("\nResults saved to scan_results.txt")