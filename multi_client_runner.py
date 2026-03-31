import subprocess
import sys

# defaults
DEFAULT_IP = "127.0.0.1"
DEFAULT_PORT = "9999"

if len(sys.argv) < 2:
    print("Usage: python multi_client_runner.py <num_clients> [server_ip] [port]")
    sys.exit()

num_clients = int(sys.argv[1])

server_ip = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_IP
port = sys.argv[3] if len(sys.argv) > 3 else DEFAULT_PORT

processes = []

for i in range(num_clients):
    client_id = f"client_{i}"
    p = subprocess.Popen([sys.executable, "client.py", client_id, server_ip, port])
    processes.append(p)

print(f"[INFO] {num_clients} clients started on {server_ip}:{port}")

try:
    for p in processes:
        p.wait()
except KeyboardInterrupt:
    print("\n[STOPPING CLIENTS]")
    for p in processes:
        p.terminate()