import threading, time

total = 0
lock = threading.Lock()

def trabajar():
    global total
    for _ in range(20):
        with lock:
            total += 10
        time.sleep(0.1)

hilos = [threading.Thread(target=trabajar) for _ in range(3)]
for h in hilos: h.start()
for h in hilos: h.join()

print(f"Total: {total}")