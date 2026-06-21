import re

sortie = """
Codes: C - connected, S - static, R - RIP, O - OSPF

C    192.168.1.0/24 is directly connected, GigabitEthernet0/0
S    10.0.0.0/8 [1/0] via 192.168.1.254
O    172.16.0.0/16 [110/2] via 192.168.1.253
S    0.0.0.0/0 [1/0] via 192.168.1.254
"""

print(f"{'TYPE':<6} {'RÉSEAU':<20} {'NEXT-HOP'}")
print("-" * 45)

for ligne in sortie.splitlines():
    # Lignes avec via
    m = re.search(r"([CSRO])\s+(\d+\.\d+\.\d+\.\d+/\d+).*via (\d+\.\d+\.\d+\.\d+)", ligne)
    if m:
        print(f"{m.group(1):<6} {m.group(2):<20} {m.group(3)}")
        continue
    # Lignes directement connectées
    m = re.search(r"([CSRO])\s+(\d+\.\d+\.\d+\.\d+/\d+).*directly connected", ligne)
    if m:
        print(f"{m.group(1):<6} {m.group(2):<20} directement connecté")

