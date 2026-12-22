# Rutas por el campus

Práctica de Estructuras de Datos y Algoritmos II. El programa calcula el trayecto con menor tiempo total en un campus ficticio y permite evitar escaleras o simular el cierre de un tramo.

## Demo visual para clase

Abre la carpeta descomprimida en VS Code, abre `demo_campus.py` y pulsa **Run Python File**. También puedes ejecutarlo con `python3 demo_campus.py` desde esa carpeta. Se abrirá el navegador con el mapa. Si no se abre automáticamente, usa la dirección que aparece en la terminal. Deja Python abierto durante la demo.

Pulsa **Ruta normal**, **Sin escaleras** y **Simular cierre** para mostrar los resultados de 5, 8 y 9 minutos. El navegador dibuja la ruta y el cálculo se realiza con `dijkstra` en `rutas_campus.py`. Todo funciona en local con Python 3 y su biblioteca estándar.

## Ejecutar en terminal

Requiere Python 3. Abre una terminal en la carpeta del proyecto. Si tu equipo usa el comando `python3`, sustituye `python` por `python3`.

| Comando | Resultado esperado |
| --- | --- |
| `python rutas_campus.py` | Entrada → Patio → Biblioteca (5 min) |
| `python rutas_campus.py --sin-escaleras` | Entrada → Pasillo → Biblioteca (8 min) |
| `python rutas_campus.py --sin-escaleras --cerrar Pasillo Biblioteca` | Entrada → Patio → Cafeteria → Biblioteca (9 min) |
| `python rutas_campus.py Cafeteria Entrada` | Cafeteria → Patio → Entrada (6 min) |
| `python rutas_campus.py Patio Patio` | Patio (0 min) |

## Tramos

| Tramo en ambos sentidos | Minutos | Escaleras |
| --- | ---: | --- |
| Entrada – Patio | 2 | No |
| Patio – Biblioteca | 3 | Sí |
| Entrada – Pasillo | 4 | No |
| Pasillo – Biblioteca | 4 | No |
| Patio – Cafeteria | 4 | No |
| Cafeteria – Biblioteca | 3 | No |

## Implementación

La red se guarda como lista de adyacencia. Se filtran los tramos antes de ejecutar Dijkstra. El algoritmo busca la menor distancia provisional recorriendo los nodos pendientes y guarda el predecesor de cada mejora para reconstruir el camino final. El coste total es O(V² + E) en el peor caso y el espacio es O(V + E), donde V es el número de lugares y E es el número de tramos del mapa.

La memoria desarrolla la justificación, el análisis de eficiencia y las pruebas.

## Publicar en GitHub

Crea un repositorio en tu cuenta, sube los archivos de la carpeta a la raíz, y confirma los cambios. Entrega al profesor el enlace al repositorio, el ZIP y la memoria en PDF. Si el repositorio es privado, dale acceso al profesor.
