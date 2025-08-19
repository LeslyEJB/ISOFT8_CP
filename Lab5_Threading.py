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
                
        elif accion == "ir al Baño":
            # El borracho intenta usar el baño de forma individual.
            print(f"{nombre} ({grupo}) necesita ir al Baño.")
            
            # Adquirir el Semáforo: Disminuye el contador interno del semáforo (de 1 a 0).
            # Si el contador ya es 0, el hilo se bloquea hasta que otro hilo lo libere.
            baño.acquire()
            try:
                print(f"{nombre} ({grupo}) ha entrado al Baño.")
                # Simula el tiempo que pasa dentro.
                time.sleep(random.uniform(1, 3))
                print(f"{nombre} ({grupo}) ha salido del Baño.")
            finally:
                # Liberar el Semáforo
                # permitiendo que otro hilo que esperaba pueda entrar.
                baño.release()


if __name__ == "__main__":
    print("¡El bar ha abierto! Comienza la noche de borrachos... \n")
    
    # REQUERIMIENTO: 3 Grupos De Borrachos De 3 Integrantes Cada Uno.
    grupos = {"A": ["Juan", "Pedro", "Luis"],
              "B": ["Carlos", "Miguel", "Jorge"],
              "C": ["Ana", "Sofía", "Laura"]}
    
    # Una lista para guardar todos los hilos que creemos.
    threads = []
    
    # Iteramos sobre el diccionario de grupos para crear los 9 hilos.
    for nombre_grupo, integrantes in grupos.items():
        for nombre_integrante in integrantes:
            # Creamos un objeto Thread.
            # target: es la función que ejecutará el hilo (nuestra función 'comportamiento_borracho').
            # args: es una tupla con los argumentos que se le pasarán a la función target.
            thread = threading.Thread(target=comportamiento_borracho, args=(nombre_integrante, nombre_grupo))
            
            # Agregamos el hilo a nuestra lista para poder gestionarlo después.
            threads.append(thread)
            
            # Iniciamos la ejecución del hilo. El programa principal no espera a que termine,
            # sino que continúa para crear y lanzar el siguiente hilo.
            thread.start()
            
    # Este bucle es para la sincronización del hilo principal.
    # El hilo principal (el que corre este script) esperará aquí.
    for thread in threads:
        # El método join() bloquea al hilo principal hasta que el hilo 'thread' haya terminado su ejecución.
        # Hacemos esto para todos los hilos para asegurarnos de que la noche termine
        # (todos los hilos completen sus 5 ciclos) antes de imprimir el mensaje final.
        thread.join()
        
    print("\n\n¡Se acabó la noche! El bar está cerrando. ¡Todos para afuera!")
