import socket
import csv
import threading
import time
import matplotlib.pyplot as plt
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

# Optional fix for Windows matplotlib
import matplotlib
matplotlib.use("TkAgg")

HOST = "0.0.0.0"
PORT = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))

print("[SERVER STARTED] Listening on port", PORT)

lock = threading.Lock()

client_last_seq = {}
client_last_seen = {}

client_stats = defaultdict(lambda: {
    "received": 0,
    "lost": 0,
    "cpu": [],
    "mem": []
})

cpu_graph = []
mem_graph = []

# ✅ OPEN CSV ONCE
csv_file = open("telemetry_log.csv", "w", newline="")
writer = csv.writer(csv_file)
writer.writerow(["client", "seq", "cpu", "mem", "timestamp"])

# Graph setup
plt.ion()
fig, ax = plt.subplots()

start_time = time.time()
total_packets = 0

# ✅ THREAD POOL
executor = ThreadPoolExecutor(max_workers=10)


# 🔥 PACKET PROCESSOR
def process_packet(data):
    global total_packets

    try:
        message = data.decode().strip()
        parts = message.split(",")

        # ✅ validation
        if len(parts) != 5:
            return

        client_id = parts[0]
        seq = int(parts[1])
        cpu = float(parts[2])
        mem = float(parts[3])
        timestamp = parts[4]

        if not (0 <= cpu <= 100 and 0 <= mem <= 100):
            return

        with lock:
            stats = client_stats[client_id]

            stats["received"] += 1
            stats["cpu"].append(cpu)
            stats["mem"].append(mem)

            # packet loss
            if client_id in client_last_seq:
                expected = client_last_seq[client_id] + 1
                if seq > expected:
                    stats["lost"] += seq - expected

            client_last_seq[client_id] = seq
            client_last_seen[client_id] = time.time()

            total_packets += 1

            writer.writerow([client_id, seq, cpu, mem, timestamp])

            # flush every 20 packets
            if total_packets % 20 == 0:
                csv_file.flush()

            cpu_graph.append(cpu)
            mem_graph.append(mem)

            if len(cpu_graph) > 30:
                cpu_graph.pop(0)
                mem_graph.pop(0)

    except Exception as e:
        print("[ERROR]", e)


# 🔥 STATS THREAD
def stats_printer():
    global total_packets

    while True:
        time.sleep(5)

        with lock:
            elapsed = time.time() - start_time
            throughput = total_packets / elapsed if elapsed > 0 else 0

            active_clients = [
                c for c, t in client_last_seen.items()
                if time.time() - t < 10
            ]

            print("\n========== SYSTEM STATS ==========")
            print(f"Total Packets: {total_packets}")
            print(f"Throughput: {round(throughput,2)} packets/sec")
            print(f"Active Clients: {len(active_clients)}")

            for client in active_clients[:5]:
                stats = client_stats[client]

                avg_cpu = sum(stats["cpu"]) / len(stats["cpu"])
                avg_mem = sum(stats["mem"]) / len(stats["mem"])

                print(f"\nClient: {client}")
                print(f"  Received: {stats['received']}")
                print(f"  Lost: {stats['lost']}")
                print(f"  Avg CPU: {round(avg_cpu,2)}")
                print(f"  Avg Mem: {round(avg_mem,2)}")

            print("=================================\n")


# ✅ START STATS THREAD ONLY (NO GRAPH THREAD!)
threading.Thread(target=stats_printer, daemon=True).start()


# 🚀 MAIN LOOP (SAFE GUI + THREADPOOL)
while True:
    data, addr = sock.recvfrom(1024)
    executor.submit(process_packet, data)

    # ✅ GRAPH UPDATE IN MAIN THREAD (FIXED ERROR)
    with lock:
        ax.clear()
        ax.plot(cpu_graph, label="CPU")
        ax.plot(mem_graph, label="Memory")
        ax.legend()
        ax.set_title("Live Telemetry Monitoring")

    plt.pause(0.01)