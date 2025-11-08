# API Colombia Mapas

Este proyecto está hecho en Python y usa varias APIs públicas de Colombia más un sistema básico de cálculo de rutas.  
Todo está organizado con un menú simple para consultar datos del país, regiones, departamentos, atracciones turísticas,
comunidades nativas y también calcular una ruta entre lugares usando coordenadas y OSRM.

El programa funciona desde la consola y muestra primero los resultados
y después vuelve al menú para que el usuario siga usando el sistema.

---

# Requisitos
- Python 3
- Librería requests

Para instalar:
```
pip install requests
```

---

# APIs usadas en este proyecto

Estas son las que usa el programa y aparecen en el menú:

1. **País Colombia:**  
   https://api-colombia.com/api/v1/Country/Colombia

2. **Regiones:**  
   https://api-colombia.com/api/v1/Region

3. **Departamentos:**  
   https://api-colombia.com/api/v1/Department

4. **Atracciones turísticas:**  
   https://api-colombia.com/api/v1/TouristicAttraction

5. **Comunidades nativas:**  
   https://api-colombia.com/api/v1/NativeCommunity

Además, para rutas:

- **Geocodificación de lugares:**  
  https://nominatim.openstreetmap.org

- **Cálculo de rutas OSRM:**  
  http://router.project-osrm.org

---

# Ejecución del programa

El archivo principal del proyecto es:

```
api_colombia_mapas.py
```

Ejecutarlo con:

```
python api_colombia_mapas.py
```

---

# Menú principal

Al iniciar el programa se muestra:

```
--- API DE COLOMBIA Y RUTAS ---
1. Información del país
2. Listar regiones
3. Listar departamentos
4. Atracciones turísticas
5. Comunidades nativas
6. Calcular ruta entre lugares
7. Salir
```

Cada número ejecuta una parte distinta del programa.

---

# Ejemplos del menú

### Ejemplo 1: Opción 1 – Información del país
```
Seleccione una opción (1-7): 1

{ "name": "Colombia", "capital": "Bogotá", ... }
```
Después de mostrar la info, vuelve al menú.

---

### Ejemplo 2: Opción 6 – Calcular ruta entre lugares
El programa pedirá:

```
Origen: Bogotá
Parada (puede dejar vacío): Melgar
Destino: Ibagué
```

Y mostrará:

```
Distancia total: 201.52 km
Tiempo estimado: 3 horas y 42 minutos

Grafo de ruta:
Bogotá -> ['Melgar']
Melgar -> ['Ibagué']
```

Luego vuelve al menú.

---

### Ejemplo 3: Opción 4 – Atracciones turísticas
```
Seleccione una opción (1-7): 4

[ { "name": "Cabo de la Vela", ... }, { "name": "La Piedra del Peñol", ... } ]
```

---

# Qué hace cada parte del programa

- **Geocodificación:** convierte un nombre de ciudad en coordenadas.
- **OSRM:** calcula distancia y tiempo aproximado entre dos puntos.
- **Grafo simple:** guarda origen → destino para mostrar la ruta.
- **Búsqueda binaria:** se usa internamente para revisar listas ordenadas.
- **APIs Colombia:** muestran datos directos de las bases de datos públicas del país.

---

# Organización del código

El proyecto queda más o menos así:

```
API_Colombia_Mapas/
│
├── api_colombia_mapas.py        (archivo principal)
└── Este (README.md)
```

---

# Cómo funciona el cálculo de rutas

1. El usuario ingresa origen, parada y destino.  
2. El programa convierte esas palabras a coordenadas.  
3. Con esas coordenadas se arma una URL de OSRM.  
4. OSRM devuelve distancia y duración.  
5. El programa suma todo y lo muestra.  
6. Se construye un grafo con origen → parada → destino.

---

# Ejemplo de funcionamiento completo

```
--- API DE COLOMBIA Y RUTAS ---
1. Información del país
2. Listar regiones
3. Listar departamentos
4. Atracciones turísticas
5. Comunidades nativas
6. Calcular ruta entre lugares
7. Salir

Seleccione una opción (1-7): 6

Origen: Cali
Parada (puede dejar vacío): 
Destino: Palmira

Distancia total: 27.4 km
Tiempo estimado: 28 minutos

Grafo de ruta:
Cali -> ['Palmira']
```

---

# Final del programa
Cuando se elige “7”:

```
Saliendo del programa.
```

Eso cierra todo.

---

# Fin
Este README explica todo el proyecto, el uso del menú,
las APIs, ejemplos reales y los comandos que se necesitan para subirlo a GitHub.
