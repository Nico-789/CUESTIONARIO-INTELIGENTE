import json


def guardar_puntaje(nombre, puntaje):
    try:
        with open("ranking.json", "r") as f:
            ranking = json.load(f)
    except FileNotFoundError:
        ranking = []

    jugador = {
        "nombre": nombre,
        "puntaje": puntaje
    }

    ranking.append(jugador)

    with open("ranking.json", "w") as f:
        json.dump(ranking, f, indent=4)


def mostrar_ranking():
    try:
        with open("ranking.json", "r") as f:
            ranking = json.load(f)
    except FileNotFoundError:
        print("No hay puntajes registrados.")
        return

    ranking.sort(key=lambda x: x["puntaje"], reverse=True)

    print("\n" + "=" * 35)
    print("           RANKING")
    print("=" * 35)

    for posicion, jugador in enumerate(ranking, start=1):
        print(f"{posicion}. {jugador['nombre']} - {jugador['puntaje']} puntos")