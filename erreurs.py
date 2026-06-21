from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException

routeurs = [
    {"name": "R1", "host": "127.0.0.1", "port": 2222},
    {"name": "R2_hors_ligne", "host": "127.0.0.1", "port": 9999},
    {"name": "R3_mauvais_mdp", "host": "127.0.0.1", "port": 2222, "bad_auth": True},
]

for r in routeurs:
    print(f"\nConnexion à {r['name']}...")
    try:
        device = {
            "device_type": "cisco_ios",
            "host": r["host"],
            "port": r["port"],
            "username": "admin",
            "password": "mauvais" if r.get("bad_auth") else "cisco123",
            "conn_timeout": 3,
        }
        with ConnectHandler(**device) as net:
            sortie = net.send_command_timing("show version", delay_factor=2)
            print(f"  [OK] {r['name']} répond : {sortie.strip()[:50]}...")

    except NetmikoTimeoutException:
        print(f"  [TIMEOUT] {r['name']} injoignable — vérifier IP/port")
    except NetmikoAuthenticationException:
        print(f"  [AUTH] {r['name']} — mauvais identifiants")
    except Exception as e:
        print(f"  [ERREUR] {r['name']} : {type(e).__name__}")

print("\nAudit terminé.")
