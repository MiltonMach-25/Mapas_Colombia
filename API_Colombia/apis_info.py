import requests

# Consultar datos desde las APIs de Colombia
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
            print("\n Datos encontrados:\n")
            print(r.json())
        else:
            print("Error al consultar la API")
    else:
        print("Opción no válida")
