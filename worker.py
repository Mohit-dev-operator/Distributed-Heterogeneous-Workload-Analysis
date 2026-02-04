import socket, argparse, time
from workload import cpu_work

parser = argparse.ArgumentParser()
parser.add_argument("--port", type=int, required=True)

# ✅ ADD THIS LINE (heterogeneity simulation)
parser.add_argument("--delay", type=float, default=0.0)

args = parser.parse_args()

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("0.0.0.0", args.port))
s.listen(5)
print(f"Worker listening on port {args.port} with delay {args.delay}s")

conn, _ = s.accept()
while True:
    data = conn.recv(1024)
    if not data:
        break

    task_id = int(data.decode())
    start = time.time()

    # ✅ ADD THIS LINE (simulate slower or faster node)
    time.sleep(args.delay)

    cpu_work(task_id)
    end = time.time()

    conn.sendall(f"done {end-start}".encode())
