from netmiko import ConnectHandler
from datetime import datetime

routeurs = [
    {"name": "R1", "host": "127.0.0.1", "port": 2222},
    {"name": "R2", "host": "127.0.0.1", "port": 2222},
]

date = datetime.now().strftime("%Y-%m-%d %H:%M")
rapport = [f"=== RAPPORT D'AUDIT RÉSEAU — {date} ===\n"]

for r in routeurs:
    print(f"\nAudit de {r['name']}...")
    rapport.append(f"\n{'='*40}")
    rapport.append(f"ÉQUIPEMENT : {r['name']}")
    rapport.append(f"{'='*40}")

    try:
        device = {
            "device_type": "cisco_ios",
            "host": r["host"],
            "port": r["port"],
            "username": "admin",
            "password": "cisco123",
        }
        with ConnectHandler(**device) as net:
            for cmd in ["show version", "show ip interface brief", "show vlan brief"]:
                sortie = net.send_command_timing(cmd, delay_factor=2)
                rapport.append(f"\n[{cmd}]")
                rapport.append(sortie.strip())
                print(f"  [OK] {cmd}")

    except Exception as e:
        rapport.append(f"[ERREUR] {e}")
        print(f"  [ERREUR] {r['name']} : {e}")

nom_fichier = f"audit_{date[:10]}.txt"
with open(nom_fichier, "w") as f:
    f.write("\n".join(rapport))

print(f"\nRapport sauvegardé -> {nom_fichier}")
