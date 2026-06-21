from netmiko import ConnectHandler

routeur = {
    "device_type": "cisco_ios",
    "host": "127.0.0.1",
    "port": 2222,
    "username": "admin",
    "password": "cisco123",
}

print("Connexion au routeur R1...")
with ConnectHandler(**routeur) as net:
    print("Connecté !\n")

    commandes = [
        "show version",
        "show ip interface brief",
        "show vlan brief",
    ]

    for cmd in commandes:
        print(f"--- {cmd} ---")
        sortie = net.send_command_timing(cmd, delay_factor=2)
        print(sortie)
        print()

print("Déconnexion propre.")
