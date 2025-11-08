import requests

# Geocodificar usando Nominatim
# ES OTRA API
def geocodificar(lugar):
    url = f"https://nominatim.openstreetmap.org/search?q={lugar},Colombia&format=json"
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}).json()
    if r:
        return r[0]["lon"], r[0]["lat"]
    return None

# Calcular ruta con OSRM
def calcular_ruta(origen, parada, destino):
    puntos = [geocodificar(origen)]
    if parada != "":
        puntos.append(geocodificar(parada))
    puntos.append(geocodificar(destino))

    if None in puntos:
        return None

    coords = ";".join([f"{lon},{lat}" for lon, lat in puntos])
    url = f"http://router.project-osrm.org/route/v1/driving/{coords}?overview=false&steps=true"
    r = requests.get(url).json()

    if "routes" not in r:
        return None

    def sumar_dist(i=0):
        rutas = r["routes"][0]["legs"]
        if i == len(rutas):
            return 0
        return rutas[i]["distance"] + sumar_dist(i + 1)

    def sumar_time(i=0):
        rutas = r["routes"][0]["legs"]
        if i == len(rutas):
            return 0
        return rutas[i]["duration"] + sumar_time(i + 1)

    distancia = sumar_dist() / 1000
    tiempo = sumar_time()

    return distancia, tiempo
