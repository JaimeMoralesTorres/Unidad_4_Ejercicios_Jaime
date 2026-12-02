import threading, time
b = threading.Barrier(3)
def corredor(id):
    time.sleep(id)
    print(f"  {id} preparado")
    b.wait()
    print(f" {id} salió")
hilos = [threading.Thread(target=corredor, args=(i,)) for i in range(3)]
for h in hilos:
    h.start()
for h in hilos:
    h.join()