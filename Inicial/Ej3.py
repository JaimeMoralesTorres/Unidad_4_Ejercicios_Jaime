import threading, time

semaforo = threading.Semaphore(2)

def entrar(id):
    if semaforo.acquire(timeout=1):
        print(f"Hilo-{id}: DENTRO")
        time.sleep(2)
        semaforo.release()
    else:
        print(f"Hilo-{id}: timeout")

hilos = [threading.Thread(target=entrar, args=(i,)) for i in range(4)]
for h in hilos: h.start()
for h in hilos: h.join()