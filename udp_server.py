# udp_server.py
import socket
import threading
import time
from datetime import datetime

HOST = "127.0.0.1"
PORT = 6000
BUFFER_SIZE = 1024


def log(msg: str) -> None:
    now = datetime.now().strftime("%H:%M:%S.%f")[:-3]
    print(f"[{now}] {msg}")


def handle_request(server_socket: socket.socket, data: bytes, addr) -> None:
    thread_name = threading.current_thread().name
    try:
        message = data.decode().strip()

        log(f"UDP START | thread={thread_name} | cliente={addr} | msg={message}")
        time.sleep(2)  # atraso simulado
        response = f"Resposta do servidor UDP para: {message}"
        server_socket.sendto(response.encode(), addr)
        log(f"UDP END   | thread={thread_name} | cliente={addr} | msg={message}")
    except Exception as e:
        log(f"UDP ERRO  | thread={thread_name} | cliente={addr} | erro={e}")


def main() -> None:
    server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server.bind((HOST, PORT))

    log(f"Servidor UDP ouvindo em {HOST}:{PORT}")

    while True:
        data, addr = server.recvfrom(BUFFER_SIZE)
        thread = threading.Thread(target=handle_request, args=(server, data, addr), daemon=True)
        thread.start()


if __name__ == "__main__":
    main()