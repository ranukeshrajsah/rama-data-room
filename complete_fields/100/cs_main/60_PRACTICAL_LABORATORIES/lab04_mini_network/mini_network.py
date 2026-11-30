"""Lab 4: mini network stack — raw-socket-free TCP echo client/server.

Demonstrates the socket API that underlies TCP: bind/listen/accept on the
server, connect/send/recv on the client. For packet-level work see the
Scapy-based extension in the lab README.
"""

import socket
import threading

HOST = "127.0.0.1"


def run_server(port_holder, ready, response=b"echo:"):
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, 0))
    srv.listen(1)
    port_holder.append(srv.getsockname()[1])
    ready.set()
    conn, addr = srv.accept()
    with conn:
        data = conn.recv(4096)
        conn.sendall(response + data)
    srv.close()


def run_client(port, message=b"hello network"):
    with socket.create_connection((HOST, port), timeout=5) as s:
        s.sendall(message)
        return s.recv(4096)


def main():
    port_holder, ready = [], threading.Event()
    t = threading.Thread(target=run_server, args=(port_holder, ready))
    t.start()
    ready.wait(5)
    reply = run_client(port_holder[0])
    t.join(5)
    print("server reply:", reply)
    assert reply == b"echo:hello network"
    print("Mini network stack check passed.")


if __name__ == "__main__":
    main()
