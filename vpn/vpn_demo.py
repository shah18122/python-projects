"""
A learning-only encrypted tunnel that shows the shape of how a VPN or proxy
works: the client scrambles its traffic, ships it to a server, and the server
unscrambles it and passes it on to the real destination (then relays the reply
back the same way). Along the way you get a feel for sockets, threads, and the
idea of encrypting a stream.

Start the server in one terminal:
    python vpn_demo.py server 9000

Then run the client against it and a target host in another:
    python vpn_demo.py client 9000 example.com 80

Important reality check: the "encryption" is a toy XOR cipher, chosen because
it's easy to read, not because it's secure. Real VPNs lean on TLS, IPSec, or
WireGuard. Never use this to protect anything you actually care about.
"""
import socket
import sys
import threading

KEY = b"demo-shared-secret-key"


def xor_cipher(data, key=KEY):
    """XOR every byte against a repeating key. Running it twice restores the original,
    which is why the same function serves as both encrypt and decrypt."""
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def pipe(source, destination, transform):
    """Relay bytes from source to destination, applying transform to each chunk."""
    try:
        while True:
            chunk = source.recv(4096)
            if not chunk:
                break
            destination.sendall(transform(chunk))
    except OSError:
        pass
    finally:
        source.close()
        destination.close()


def run_server(port):
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("0.0.0.0", port))
    listener.listen(5)
    print(f"[server] listening on port {port}")

    while True:
        client, address = listener.accept()
        print(f"[server] connection from {address}")
        # The client's opening bytes decode to "host:port" — where to forward this connection
        header = xor_cipher(client.recv(1024)).decode().strip()
        host, _, target_port = header.partition(":")

        upstream = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        upstream.connect((host, int(target_port)))

        # Two relays run at once: inbound bytes get decrypted, replies get re-encrypted
        threading.Thread(target=pipe, args=(client, upstream, xor_cipher), daemon=True).start()
        threading.Thread(target=pipe, args=(upstream, client, xor_cipher), daemon=True).start()


def run_client(server_port, target_host, target_port):
    tunnel = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    tunnel.connect(("127.0.0.1", server_port))
    tunnel.sendall(xor_cipher(f"{target_host}:{target_port}".encode()))

    request = (f"GET / HTTP/1.1\r\nHost: {target_host}\r\nConnection: close\r\n\r\n").encode()
    tunnel.sendall(xor_cipher(request))

    print(f"[client] sent request to {target_host}:{target_port} through the tunnel\n")
    while True:
        chunk = tunnel.recv(4096)
        if not chunk:
            break
        sys.stdout.write(xor_cipher(chunk).decode(errors="replace"))
    tunnel.close()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    mode = sys.argv[1]
    if mode == "server":
        run_server(int(sys.argv[2]))
    elif mode == "client":
        run_client(int(sys.argv[2]), sys.argv[3], int(sys.argv[4]))
    else:
        print(__doc__)
