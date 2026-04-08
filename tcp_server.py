# tcp_server.py
import socket
import threading
import time
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000


def log(msg: str) -> None:
    now = datetime.now().strftime("%H:%M:%S.%f")[:-3]
    print(f"[{now}] {msg}")


def handle_client(conn: socket.socket, addr) -> None:
    thread_name = threading.current_thread().name
    try:
        data = conn.recv(1024)
        message = data.decode().strip()

        log(f"TCP START | thread={thread_name} | cliente={addr} | msg={message}")
        time.sleep(2)  # atraso simulado
        response = f"Resposta do servidor TCP para: {message}"
        conn.sendall(response.encode())
        log(f"TCP END   | thread={thread_name} | cliente={addr} | msg={message}")
    except Exception as e:
        log(f"TCP ERRO  | thread={thread_name} | cliente={addr} | erro={e}")
    finally:
        conn.close()


def main() -> None:
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    log(f"Servidor TCP ouvindo em {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
        thread.start()


if __name__ == "__main__":
    main()