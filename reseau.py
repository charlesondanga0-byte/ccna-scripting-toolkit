import ipaddress

# Définir un réseau
reseau = ipaddress.ip_network("192.168.1.0/24", strict=False)

print(f"Réseau      : {reseau}")
print(f"Masque      : {reseau.netmask}")
print(f"Passerelle  : {list(reseau.hosts())[0]}")
print(f"Broadcast   : {reseau.broadcast_address}")
print(f"Nb d'hôtes  : {reseau.num_addresses - 2}")

# Vérifier si une IP appartient au réseau
ip_test = ipaddress.ip_address("192.168.1.50")
if ip_test in reseau:
    print(f"\n{ip_test} appartient au réseau {reseau}")
else:
    print(f"\n{ip_test} n'appartient PAS au réseau {reseau}")
