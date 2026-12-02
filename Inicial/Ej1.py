import threading

lista = []
lock = threading.Lock()

def añadir(letra):
    global lista
    for _ in range(5):
        with lock:
            lista.append(letra)

h1 = threading.Thread(target=añadir, args=("A",))
h2 = threading.Thread(target=añadir, args=("B",))
h1.start()
h2.start()
h1.join()
h2.join()

print(lista)