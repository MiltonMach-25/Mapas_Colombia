# Clase Nodo para el grafo
class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.vecinos = []

# Clase Grafo para rutas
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
        print("\n Rutas guardadas en forma de grafo: ")
        for n, obj in self.nodos.items():
            print(n, "->", obj.vecinos)
