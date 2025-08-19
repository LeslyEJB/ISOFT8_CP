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
