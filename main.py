from quiz import jugar
from ranking import mostrar_ranking



def mostrar_menu():
    while True:
        print("\n" + "=" * 35)
        print("        QUIZ APP")
        print("=" * 35)
        print("1. Jugar")
        print("2. Ver Ranking")
        print("3. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            jugar()

        elif opcion == "2":
            mostrar_ranking()

        elif opcion == "3":
            print("\n¡Gracias por jugar!")
            break

        else:
            print("\nOpción inválida.")


mostrar_menu()
