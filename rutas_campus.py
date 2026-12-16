"""Buscador de rutas en un campus ficticio."""

import argparse
from math import inf

# Cada tramo funciona en ambos sentidos.
# (inicio, fin, minutos, tiene_escaleras)
TRAMOS = [
    ("Entrada", "Patio", 2, False),
    ("Patio", "Biblioteca", 3, True),
    ("Entrada", "Pasillo", 4, False),
    ("Pasillo", "Biblioteca", 4, False),
    ("Patio", "Cafeteria", 4, False),
    ("Cafeteria", "Biblioteca", 3, False),
]
LUGARES = sorted({lugar for a, b, _, _ in TRAMOS for lugar in (a, b)})


def crear_grafo(sin_escaleras=False, cierre=None):
    """Construye la lista de adyacencia con los tramos permitidos."""
    grafo = {lugar: [] for lugar in LUGARES}
    for inicio, fin, minutos, escaleras in TRAMOS:
        if (sin_escaleras and escaleras) or cierre == {inicio, fin}:
            continue
        grafo[inicio].append((fin, minutos))
        grafo[fin].append((inicio, minutos))
    return grafo


def dijkstra(grafo, origen, destino):
    """Devuelve el camino y su coste, o una lista vacía e infinito."""
    distancias = dict.fromkeys(grafo, inf)
    anteriores = {}
    pendientes = set(grafo)
    distancias[origen] = 0

    while pendientes:
        actual = min(pendientes, key=distancias.__getitem__)
        if distancias[actual] == inf:
            break
        if actual == destino:
            camino = [destino]
            while camino[-1] != origen:
                camino.append(anteriores[camino[-1]])
            return camino[::-1], distancias[destino]

        pendientes.remove(actual)
        for vecino, minutos in grafo[actual]:
            nuevo_coste = distancias[actual] + minutos
            if vecino in pendientes and nuevo_coste < distancias[vecino]:
                distancias[vecino] = nuevo_coste
                anteriores[vecino] = actual
    return [], inf


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("origen", nargs="?", default="Entrada", choices=LUGARES)
    parser.add_argument("destino", nargs="?", default="Biblioteca", choices=LUGARES)
    parser.add_argument("--sin-escaleras", action="store_true")
    parser.add_argument("--cerrar", metavar=("LUGAR_A", "LUGAR_B"), nargs=2)
    args = parser.parse_args()

    cierre = None
    if args.cerrar:
        cierre = set(args.cerrar)
        if not any(cierre == {a, b} for a, b, _, _ in TRAMOS):
            parser.error("Ese tramo no existe. Consulta el mapa en el README.")

    grafo = crear_grafo(args.sin_escaleras, cierre)
    camino, tiempo = dijkstra(grafo, args.origen, args.destino)
    if camino:
        print(" -> ".join(camino))
        print(f"Tiempo total: {tiempo} min")
    else:
        print("No hay una ruta con las condiciones elegidas.")


if __name__ == "__main__":
    main()
