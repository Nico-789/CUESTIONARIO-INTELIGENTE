import random
import threading
from inputimeout import inputimeout, TimeoutOccurred
from preguntas import preguntas
import time
from ranking import guardar_puntaje
tiempo_activo = True
segundos_restantes = 30


def jugar():
    global tiempo_activo
    global segundos_restantes
    preguntas_juego = random.sample(preguntas, 10)
    puntaje = 0

    for num_pregunta, pregunta in enumerate(preguntas_juego, start=1):
        tiempo_agotado = False

        print(f"\nPregunta {num_pregunta}/10")
        print(pregunta["pregunta"])

        for num_opcion, opcion in enumerate(pregunta["opciones"], start=1):
            print(f"{num_opcion}. {opcion}")

        tiempo_activo=True
        segundos_restantes = 30
        hilo = threading.Thread(target=contador)
        hilo.start()

        opcion_usuario = -1

        while opcion_usuario > 2 or opcion_usuario < 0:
            try:
                opcion_usuario = int(
                    inputimeout("Seleccione una opción: ", timeout=30)
                ) - 1

            except ValueError:
                print("Debe ingresar un número")
                opcion_usuario = -1

            except TimeoutOccurred:
                tiempo_agotado = True
                break

        if tiempo_agotado:
            print("Tiempo agotado")
            print(f"Respuesta correcta: "
            f"{pregunta['opciones'][pregunta['correcta']]}")
            tiempo_activo = False
            hilo.join()
            continue

        tiempo_activo=False
        hilo.join()

        if opcion_usuario == pregunta["correcta"]:
            puntaje += segundos_restantes
            print("¡Correcto!")
            print(f"Ganaste {segundos_restantes} puntos.")
            print(pregunta["descripcion"])

        else:
            print("Incorrecto.")
            print(
                f"Respuesta correcta: "
                f"{pregunta['opciones'][pregunta['correcta']]}"
            )

    print("\nJuego terminado.")
    print(f"Puntaje final: {puntaje} puntos")
    nombre = input("Ingrese su nombre: ")
    guardar_puntaje(nombre, puntaje)
    



def contador():
    global segundos_restantes
    global tiempo_activo

    for i in range(30, -1, -1):
        if not tiempo_activo:
            break
        segundos_restantes = i
        print(i)
        time.sleep(1)
            

        