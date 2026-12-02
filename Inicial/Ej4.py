import threading, sys

contador = 0
sys.setswitchinterval(1e-6)
def sumar(c):
    return c + 1

def inc():
    global contador
    for _ in range(5000):
        contador = sumar(contador)
hilos = [threading.Thread(target=inc) for _ in range(2)]
for h in hilos:
    h.start()
for h in hilos:
    h.join()
print(contador)