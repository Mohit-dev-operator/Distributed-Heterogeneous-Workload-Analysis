
import socket, sys, time

TASKS = 10

def send_task(worker, task_id):
    worker.sendall(str(task_id).encode())
    start = time.time()
    result = worker.recv(1024).decode()
    end = time.time()
    return end - start, result

def main():
    workers = []
    for addr in sys.argv[1:]:
        host, port = addr.split(":")
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((host, int(port)))
        workers.append(s)

    times = []
    for i in range(TASKS):
        w = workers[i % len(workers)]
        t, _ = send_task(w, i)
        times.append(t)
        print(f"Task {i} completed in {t:.4f}s")

    print("Average latency:", sum(times)/len(times))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python master.py host:port ...")
        sys.exit(1)
    main()
