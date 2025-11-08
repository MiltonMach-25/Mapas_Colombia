import requests
from grafo_col import Grafo
from rutas_col import calcular_ruta
from apis_info import mostrar_info_api
from busqueda_binaria import busqueda_binaria

# Menú principal de Colombia
def menu():
    while True:
        print("\n ------- BIENVENIDO AL PROGRAMA DE MAPAS DE COLOMBIA -------")
        print("1. Información del país")
        print("2. Listar regiones")
        print("3. Listar departamentos")
        print("4. Atracciones turísticas")
        print("5. Comunidades nativas")
        print("6. Calcular ruta entre lugares")
        print("7. Salir")

        op = input("\nSeleccione una opción (1-7): ")

        if op == "7":
            print("\nGracias por usar el programa :)")
            break

        if op == "6":
            origen = input("Origen: ")
            parada = input("Parada (puede dejar vacío): ")
            destino = input("Destino: ")

            datos = calcular_ruta(origen, parada, destino)

            if datos:
                distancia, tiempo = datos
                horas = int(tiempo // 3600)
                minutos = int((tiempo % 3600) // 60)

                print("\n Resultados del cálculo:")
                print("Distancia:", round(distancia, 2), "km")
                print("Tiempo:", horas, "horas y", minutos, "minutos")

                grafo = Grafo()
                if parada != "":
                    grafo.agregar(origen, parada)
                    grafo.agregar(parada, destino)
                else:
                    grafo.agregar(origen, destino)

                grafo.mostrar()

                lugares = [origen, destino]
                if parada != "":
                    lugares.append(parada)
                lugares.sort()

                busqueda = busqueda_binaria(lugares, origen)
                print("\n¿El origen está en la lista ordenada?:", busqueda)

            else:
                print("No se pudo calcular la ruta.")

        else:
            mostrar_info_api(op)

menu()
