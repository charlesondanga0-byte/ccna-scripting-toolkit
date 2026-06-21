import socket

def tester_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)  # 1 seconde max
    try:
        s.connect((ip, port))
        s.close()
        return True
    except:
        return False

# Test sur plusieurs IPs et ports
cibles = [
    ("8.8.8.8", 53),    # DNS Google, port 53
    ("1.1.1.1", 53),    # DNS Cloudflare, port 53
    ("8.8.8.8", 22),    # SSH sur Google DNS (fermé)
]

for ip, port in cibles:
    if tester_port(ip, port):
        print(f"[OUVERT]  {ip}:{port}")
    else:
        print(f"[FERMÉ]   {ip}:{port}")
