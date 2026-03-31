Distributed Telemetry Monitoring System

 Overview

The Distributed Telemetry Monitoring System is a real-time monitoring platform that simulates multiple clients sending system metrics (CPU and Memory usage) to a centralized server using the UDP protocol.

The server processes incoming data concurrently, detects packet loss, visualizes metrics in real time, and logs all telemetry data for analysis.

 Features
 Real-time telemetry data transmission using UDP
 Multi-client simulation (supports 100+ clients)
 Concurrent packet processing using ThreadPool
 Packet loss detection using sequence numbers
 Live graph visualization (CPU & Memory)
 CSV logging for analysis
 System statistics (throughput, active clients, averages)


Architecture

Clients (Multiple)
       ↓
   UDP Network
       ↓
Server Dashboard
       ↓
Processing → Graph → CSV Logs → Stats

Project Structure

telemetry_project/
│
├── client.py                 # Single telemetry client
├── multi_client_runner.py    # Runs multiple clients
├── server_dashboard.py       # Main server + dashboard
└── telemetry_log.csv         # Generated log file

How It Works

🔹 Client
Generates random CPU & Memory values
Adds sequence number and timestamp
Sends data to server via UDP
🔹 Multi-Client Runner
Spawns multiple client processes
Simulates real-world distributed systems
🔹 Server
Receives UDP packets
Processes data using ThreadPool (multithreading)
Detects packet loss using sequence numbers
Updates real-time graph
Logs data into CSV
Displays system statistics
▶️ How to Run
1️⃣ Start Server
python server_dashboard.py
2️⃣ Run Clients
python multi_client_runner.py 20

This starts 20 clients (you can increase to 50 or 100)

Output

Terminal Output
Total packets
Throughput (packets/sec)
Active clients
Average CPU & Memory
Graph Window
Live CPU usage
Live Memory usage
CSV File
telemetry_log.csv


Stores:

client_id, seq, cpu, mem, timestamp

Key Concepts Used
Socket Programming (UDP)
Multithreading (ThreadPoolExecutor)
Distributed Systems Simulation
Real-time Data Processing
Data Visualization (Matplotlib)
File Handling (CSV Logging)

Why UDP?
Faster than TCP
No connection overhead
Suitable for real-time systems
Packet loss handled using sequence numbers

Packet Loss Detection

Each packet includes a sequence number.

Example:

Received: 1, 2, 4
Missing: 3 → Packet loss detected

Real-World Applications

This system is similar to monitoring tools like:

Prometheus
Grafana

Used in:

Cloud infrastructure monitoring
DevOps systems
IoT telemetry
Server health tracking
Future Improvements
Web dashboard (Flask / Streamlit)
Docker containerization
Integration with Prometheus + Grafana
Database storage (instead of CSV)
Authentication & security

Author

VIDYA SRI GANESH 
ISIRI SHETTY
PRATHEEK SHETTY

Conclusion

This project demonstrates a scalable telemetry system where multiple clients send real-time system metrics to a central server. The system efficiently processes, analyzes, and visualizes data, simulating real-world monitoring systems used in distributed environments.

