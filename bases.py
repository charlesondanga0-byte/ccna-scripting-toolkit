# Variables
nom = "Charles"
ville = "Séoul"
age = 25

# Affichage
print(f"Bonjour {nom}, tu es à {ville}")
print(f"Type de 'age' : {type(age)}")

# Liste
ips = ["8.8.8.8", "1.1.1.1", "192.168.1.1"]
print(f"Nombre d'IPs : {len(ips)}")

# Boucle
for ip in ips:
    print(f"  -> {ip}")
