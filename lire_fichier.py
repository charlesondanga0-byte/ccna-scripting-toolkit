# Lire ips.txt et afficher chaque IP
with open("ips.txt", "r") as fichier:
    for ligne in fichier:
        ip = ligne.strip()  # enlève le \n en fin de ligne
        print(f"IP trouvée : {ip}")
