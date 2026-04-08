# tcp_client.py
import socket
import threading
import time
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000
N = 50


def log(msg: str) -> None:
    now = datetime.now().strftime("%H:%M:%S.%f")[:-3]
    print(f"[{now}] {msg}")


def send_request(i: int) -> None:
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))

        message = f"requisição TCP {i}"
        start = time.time()

        client.sendall(message.encode())
        response = client.recv(1024).decode()

        elapsed = time.time() - start
        log(f"CLIENT TCP | req={i:02d} | resposta='{response}' | tempo={elapsed:.2f}s")
        client.close()
    except Exception as e:
        log(f"CLIENT TCP | req={i:02d} | erro={e}")


def main() -> None:
    threads = []
    total_start = time.time()

    for i in range(1, N + 1):
        t = threading.Thread(target=send_request, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    total_elapsed = time.time() - total_start
    log(f"Todas as {N} requisições TCP terminaram em ~{total_elapsed:.2f}s")


if __name__ == "__main__":
    main()