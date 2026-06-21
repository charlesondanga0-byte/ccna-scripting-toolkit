import subprocess
import socket
import ipaddress

def ping(ip):
    r = subprocess.run(["ping", "-c", "1", "-W", "1", ip],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return r.returncode == 0

def tester_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        s.connect((ip, port))
        s.close()
        return True
    except:
        return False

reseau = ipaddress.ip_network("192.168.1.0/24", strict=False)
rapport = []

with open("ips.txt", "r") as f:
    for ligne in f:
        ip = ligne.strip()
        ping_ok = ping(ip)
        port_22 = tester_port(ip, 22)
        port_53 = tester_port(ip, 53)
        in_reseau = ipaddress.ip_address(ip) in reseau

        ligne_rapport = (
            f"{ip} | ping={'OK' if ping_ok else 'KO'} | "
            f"SSH={'ouvert' if port_22 else 'fermé'} | "
            f"DNS={'ouvert' if port_53 else 'fermé'} | "
            f"réseau={'oui' if in_reseau else 'non'}"
        )
        print(ligne_rapport)
        rapport.append(ligne_rapport)

with open("rapport_python.txt", "w") as f:
    f.write("\n".join(rapport))

print("\nRapport sauvegardé dans rapport_python.txt")
