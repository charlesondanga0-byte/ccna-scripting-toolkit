import subprocess

def ping(ip):
    resultat = subprocess.run(
        ["ping", "-c", "1", "-W", "1", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    return resultat.returncode == 0  # 0 = succès, autre = échec

with open("ips.txt", "r") as fichier:
    for ligne in fichier:
        ip = ligne.strip()
        if ping(ip):
            print(f"[OK]  {ip} est ACCESSIBLE")
        else:
            print(f"[KO]  {ip} est INACCESSIBLE")
