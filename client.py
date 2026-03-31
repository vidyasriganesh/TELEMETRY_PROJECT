import socket
import time
import random
import sys

if len(sys.argv) < 4:
    print("Usage: python client.py <client_id> <server_ip> <port>")
    sys.exit()

client_id = sys.argv[1]
SERVER_IP = sys.argv[2]
PORT = int(sys.argv[3])

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

seq = 1

print(f"[STARTED] Client: {client_id}")

while True:
    try:
        # simulate packet loss (10%)
        if random.random() < 0.1:
            print(f"[DROPPED] {client_id} seq:{seq}")
            seq += 1
            time.sleep(1)
            continue

        cpu = random.randint(10, 90)
        mem = random.randint(20, 95)
        timestamp = int(time.time())

        message = f"{client_id},{seq},{cpu},{mem},{timestamp}"

        sock.sendto(message.encode(), (SERVER_IP, PORT))

        print(f"[SENT] {message}")

        seq += 1
        time.sleep(1)

    except Exception as e:
        print(f"[ERROR] {e}")