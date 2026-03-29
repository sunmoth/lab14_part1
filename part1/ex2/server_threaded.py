import socket
import threading

def handle_client(conn, addr):
    print("New connection:", addr)
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            message = data.decode()
            print("Received from {}: {}".format(addr, message))
            conn.sendall(data)
            if message == "exit":
                break
    finally:
        conn.close()

ss = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ss.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
ss.bind(("0.0.0.0", 4444))
ss.listen(5)
print("Threaded server listening on 0.0.0.0:4444")

while True:
    conn, addr = ss.accept()
    t = threading.Thread(target=handle_client, args=(conn, addr))
    t.start()
