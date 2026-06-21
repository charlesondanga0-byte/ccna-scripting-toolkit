from netmiko import ConnectHandler
from datetime import datetime

routeurs = [
    {"name": "R1", "host": "127.0.0.1", "port": 2222},
    {"name": "R2", "host": "127.0.0.1", "port": 2222},
]

date = datetime.now().strftime("%Y-%m-%d")

for r in routeurs:
    print(f"Connexion à {r['name']}...")
    try:
        device = {
            "device_type": "cisco_ios",
            "host": r["host"],
            "port": r["port"],
            "username": "admin",
            "password": "cisco123",
        }
        with ConnectHandler(**device) as net:
            config = net.send_command_timing("show running-config", delay_factor=2)
            nom_fichier = f"backup_{r['name']}_{date}.txt"
            with open(nom_fichier, "w") as f:
                f.write(config)
            print(f"[OK] Config {r['name']} sauvegardée -> {nom_fichier}")
    except Exception as e:
        print(f"[ERREUR] {r['name']} : {e}")

print("\nBackup terminé.")
