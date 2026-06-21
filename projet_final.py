from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException
from datetime import datetime
import re

routeurs = [
    {"name": "R1", "host": "127.0.0.1", "port": 2222},
    {"name": "R2", "host": "127.0.0.1", "port": 2222},
    {"name": "R3_offline", "host": "127.0.0.1", "port": 9999},
]

date = datetime.now().strftime("%Y-%m-%d %H:%M")
rapport = [f"=== AUDIT FINAL — {date} ===\n"]

def parser_interfaces(sortie):
    interfaces = []
    for ligne in sortie.splitlines():
        m = re.search(r"(\S+)\s+(\d+\.\d+\.\d+\.\d+|unassigned)\s+\S+\s+\S+\s+(\S+)", ligne)
        if m:
            interfaces.append({
                "interface": m.group(1),
                "ip": m.group(2),
                "status": m.group(3)
            })
    return interfaces

def parser_vlans(sortie):
    vlans = []
    for ligne in sortie.splitlines():
        m = re.search(r"^(\d+)\s+(\S+)\s+(active|act/lshut)", ligne)
        if m:
            vlans.append({"id": m.group(1), "nom": m.group(2)})
    return vlans

for r in routeurs:
    print(f"\nAudit de {r['name']}...")
    section = [f"\n{'='*45}", f"ÉQUIPEMENT : {r['name']}", f"{'='*45}"]

    try:
        device = {
            "device_type": "cisco_ios",
            "host": r["host"],
            "port": r["port"],
            "username": "admin",
            "password": "cisco123",
            "conn_timeout": 3,
        }
        with ConnectHandler(**device) as net:
            # Interfaces
            sortie_int = net.send_command_timing("show ip interface brief", delay_factor=2)
            interfaces = parser_interfaces(sortie_int)
            section.append("\nINTERFACES :")
            for i in interfaces:
                section.append(f"  {i['interface']:<25} {i['ip']:<18} {i['status']}")

            # VLANs
            sortie_vlan = net.send_command_timing("show vlan brief", delay_factor=2)
            vlans = parser_vlans(sortie_vlan)
            section.append("\nVLANs ACTIFS :")
            for v in vlans:
                section.append(f"  VLAN {v['id']:<5} {v['nom']}")

            section.append("\nSTATUT : OK")
            print(f"  [OK] {len(interfaces)} interfaces, {len(vlans)} VLANs")

    except NetmikoTimeoutException:
        section.append("STATUT : TIMEOUT — équipement injoignable")
        print(f"  [TIMEOUT] {r['name']} injoignable")
    except NetmikoAuthenticationException:
        section.append("STATUT : ERREUR AUTH — mauvais identifiants")
        print(f"  [AUTH] {r['name']} — mauvais identifiants")
    except Exception as e:
        section.append(f"STATUT : ERREUR — {type(e).__name__}")
        print(f"  [ERREUR] {r['name']} : {type(e).__name__}")

    rapport.extend(section)

nom_fichier = f"audit_final_{date[:10]}.txt"
with open(nom_fichier, "w") as f:
    f.write("\n".join(rapport))

print(f"\nRapport sauvegardé -> {nom_fichier}")
