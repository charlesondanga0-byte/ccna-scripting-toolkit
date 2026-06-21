import socket
import threading
import paramiko

# Clé RSA pour le serveur SSH
cle = paramiko.RSAKey.generate(1024)

REPONSES = {
    "show version": "Cisco IOS Version 15.1, Router R1, uptime 1 day",
    "show ip interface brief": (
        "Interface              IP-Address      OK? Method Status\n"
        "GigabitEthernet0/0     192.168.1.1     YES manual up\n"
        "GigabitEthernet0/1     unassigned      YES unset  down"
    ),
    "show vlan brief": (
        "VLAN Name              Status\n"
        "1    default           active\n"
        "10   ADMIN             active\n"
        "20   USERS             active"
    ),
    "show running-config": "hostname R1\nip domain-name ccna.lab\nusername admin privilege 15",
}

class ServeurCisco(paramiko.ServerInterface):
    def check_auth_password(self, username, password):
        if username == "admin" and password == "cisco123":
            return paramiko.AUTH_SUCCESSFUL
        return paramiko.AUTH_FAILED

    def check_channel_request(self, kind, chanid):
        if kind == "session":
            return paramiko.OPEN_SUCCEEDED
        return paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED

    def check_channel_shell_request(self, channel):
        return True

    def check_channel_pty_request(self, channel, term, width, height, pixelwidth, pixelheight, modes):
        return True

def gerer_client(conn):
    transport = paramiko.Transport(conn)
    transport.add_server_key(cle)
    serveur = ServeurCisco()
    transport.start_server(server=serveur)
    canal = transport.accept(10)
    if canal is None:
        return
    canal.send("R1#")
    tampon = ""
    while True:
        data = canal.recv(1024).decode("utf-8", errors="ignore")
        if not data:
            break
        for char in data:
            if char in ("\r", "\n"):
                commande = tampon.strip()
                tampon = ""
                if commande == "exit":
                    canal.send("\r\nGoodbye\r\n")
                    canal.close()
                    return
                reponse = REPONSES.get(commande, f"% Unknown command: {commande}")
                canal.send(f"\r\n{reponse}\r\nR1#")
            else:
                tampon += char
    canal.close()

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("127.0.0.1", 2222))
sock.listen(5)
print("Faux routeur Cisco démarré sur 127.0.0.1:2222")
print("Appuie sur Ctrl+C pour arrêter\n")
while True:
    conn, addr = sock.accept()
    threading.Thread(target=gerer_client, args=(conn,), daemon=True).start()
