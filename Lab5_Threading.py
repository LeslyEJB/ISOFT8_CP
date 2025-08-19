import threading  # La librería principal para crear y gestionar hilos.
import time       # Para simular el paso del tiempo con la función sleep().
import random     # Para que cada borracho elija acciones y tiempos de espera aleatorios.

# Definición de los RECURSOS COMPARTIDOS y sus primitivas de sincronización
# REGLA: La Rockola puede ser usada por 1 grupo a la vez.
# Usamos un Lock para garantizar que solo un hilo (en representación de su grupo)
# pueda tomar el control de la rockola en un momento dado.
rockola = threading.Lock()

# REGLA: La mesa de billar solo puede ser usada por 1 grupo a la vez.
# Al igual que con la rockola, un Lock es ideal para el acceso exclusivo por grupo.
mesa_billar = threading.Lock()

# REGLA: El baño solo puede ser usado por 1 borracho a la vez.
# Un Semáforo inicializado en 1 es perfecto. Permite que solo 1 hilo
# adquiera el recurso a la vez. Funciona como un Lock, pero es más flexible
# si en el futuro quisiéramos un baño con múltiples cubículos.
baño = threading.Semaphore(1)
# Esta función define el comportamiento de un borracho durante 5 ciclos.
def comportamiento_borracho(nombre, grupo):
    print(f"{nombre} del grupo '{grupo}' ha llegado al bar.")
    
    # REGLA: Todos los grupos deben completar 5 ciclos de actividades.
    for i in range(5):
        # En cada ciclo, el borracho elige una acción al azar.
        accion = random.choice(["usar Rockola", "jugar Billar", "ir al Baño"])
        
        print(f"\n--- Ciclo {i+1} para {nombre} ({grupo}) ---")

        if accion == "usar Rockola":
            # El borracho intenta usar la rockola para su grupo.
            print(f"{nombre} ({grupo}) quiere poner música en la Rockola para su grupo.")
            
            # Adquirir el Lock: El hilo intenta tomar el control de la rockola.
            # Si otro grupo la está usando, este hilo se quedará bloqueado aquí hasta que se libere.
            rockola.acquire()
            try:
                # Una vez adquirido el lock, el grupo usa la rockola.
                print(f"¡El GRUPO '{grupo}' está usando la Rockola! ({nombre} elige la canción).")
                # Se simula el tiempo que el grupo pasa en la rockola.
                time.sleep(random.uniform(2, 4))
                print(f"El GRUPO '{grupo}' ha terminado con la Rockola.")
            finally:
                # Liberar el Lock
                # Se usa un bloque try/finally para asegurar que el lock se libere incluso si ocurre un error.
                rockola.release()
                
        elif accion == "jugar Billar":
            print(f"{nombre} ({grupo}) quiere jugar billar con su grupo.")
            
            # Adquirir el Lock de la mesa de billar.
            mesa_billar.acquire()
            try:
                print(f"¡El GRUPO '{grupo}' está jugando en la Mesa de Billar!")
                # Simula el tiempo del juego.
                time.sleep(random.uniform(3, 5))
                print(f"El GRUPO '{grupo}' ha liberado la Mesa de Billar.")
            finally:
                # Liberar el Lock para que otro grupo pueda jugar.
                mesa_billar.release()
