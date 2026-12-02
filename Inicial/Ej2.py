
import threading

rlock = threading.RLock()

def función_interna():
    with rlock:
        print("🔹 Función interna: lock adquirido")

def función_externa():
    with rlock:
        print("🔸 Función externa: lock adquirido")
        función_interna()

función_externa()