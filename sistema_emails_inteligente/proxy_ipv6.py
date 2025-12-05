import socket

HOST = "::1"
PORT = 8080

sock = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

sock.bind((HOST, PORT))
sock.listen(5)

print("\n✅ PROXY IPv6 ATIVO")
print(f"Endereço: [{HOST}]")
print(f"Porta: {PORT}")
print("Aguardando conexão...\n")

while True:
    conn, addr = sock.accept()

    print(f"📡 Conexão recebida de: {addr}")

    conn.send(b"Conexao com proxy IPv6 realizada com sucesso!")

    conn.close()
