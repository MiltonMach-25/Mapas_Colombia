import requests

# Título: Clase Nodo
class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.vecinos = []

# Título: Clase Grafo
class Grafo:
    def __init__(self):
        self.nodos = {}

    def agregar(self, origen, destino):
        if origen not in self.nodos:
            self.nodos[origen] = Nodo(origen)
        if destino not in self.nodos:
            self.nodos[destino] = Nodo(destino)
        self.nodos[origen].vecinos.append(destino)

    def mostrar(self):
        print("\nGrafo de ruta:")
        for nombre, nodo in self.nodos.items():
            print(f"{nombre} -> {nodo.vecinos}")

# Título: Función para geocodificar lugares
def geocodificar(lugar):
    url = f"https://nominatim.openstreetmap.org/search?q={lugar},Colombia&format=json"
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}).json()
    if r:
        return r[0]["lon"], r[0]["lat"]
    return None

# Título: Calcular la ruta usando OSRM
def calcular_ruta(origen, parada, destino):
    puntos = [geocodificar(origen)]
    if parada:
        puntos.append(geocodificar(parada))
    puntos.append(geocodificar(destino))

    if None in puntos:
        return None

    coords = ";".join([f"{lon},{lat}" for lon, lat in puntos])
    url = f"http://router.project-osrm.org/route/v1/driving/{coords}?overview=false&steps=true"
    r = requests.get(url).json()

    if "routes" not in r:
        return None

    def sumar_distancias(i=0):
        rutas = r["routes"][0]["legs"]
        if i == len(rutas):
            return 0
        return rutas[i]["distance"] + sumar_distancias(i + 1)

    def sumar_tiempos(i=0):
        rutas = r["routes"][0]["legs"]
        if i == len(rutas):
            return 0
        return rutas[i]["duration"] + sumar_tiempos(i + 1)

    distancia = sumar_distancias() / 1000
    tiempo = sumar_tiempos()
    return distancia, tiempo

# Título: Búsqueda binaria para lugares
def busqueda_binaria(lista, valor, inicio=0, fin=None):
    if fin is None:
        fin = len(lista) - 1
    if inicio > fin:
        return False
    medio = (inicio + fin) // 2
    if lista[medio] == valor:
        return True
    elif lista[medio] < valor:
        return busqueda_binaria(lista, valor, medio + 1, fin)
    else:
        return busqueda_binaria(lista, valor, inicio, medio - 1)

# Título: Función para mostrar datos de APIs de Colombia
def mostrar_info_api(opcion):
    apis = {
        "1": "https://api-colombia.com/api/v1/Country/Colombia",
        "2": "https://api-colombia.com/api/v1/Region",
        "3": "https://api-colombia.com/api/v1/Department",
        "4": "https://api-colombia.com/api/v1/TouristicAttraction",
        "5": "https://api-colombia.com/api/v1/NativeCommunity"
    }
    if opcion in apis:
        r = requests.get(apis[opcion])
        if r.status_code == 200:
            print(r.json())
        else:
            print("No se pudo obtener información.")
    else:
        print("Opción no válida.")

# Título: Menú principal
def menu():
    print("\n--- API DE COLOMBIA Y RUTAS ---")
    print("1. Información del país (API-Colombia)")
    print("2. Listar regiones")
    print("3. Listar departamentos")
    print("4. Atracciones turísticas")
    print("5. Comunidades nativas")
    print("6. Calcular ruta entre lugares")
    print("7. Salir")

    while True:
        op = input("\nSeleccione una opción (1-7): ")
        if op == "7":
            print("Saliendo del programa.")
            break
        elif op == "6":
            origen = input("Origen: ")
            parada = input("Parada (puede dejar vacío): ")
            destino = input("Destino: ")

            datos = calcular_ruta(origen, parada, destino)
            if datos:
                distancia, tiempo = datos
                horas = int(tiempo // 3600)
                minutos = int((tiempo % 3600) // 60)
                print(f"\nDistancia total: {round(distancia, 2)} km")
                print(f"Tiempo estimado: {horas} horas y {minutos} minutos")

                grafo = Grafo()
                if parada:
                    grafo.agregar(origen, parada)
                    grafo.agregar(parada, destino)
                else:
                    grafo.agregar(origen, destino)
                grafo.mostrar()
            else:
                print("No se pudo calcular la ruta.")
        else:
            mostrar_info_api(op)

menu()
