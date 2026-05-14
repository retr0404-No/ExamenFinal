import heapq

def a_estrella(grafo, inicio, meta, heuristica):
    frontera = []
    heapq.heappush(frontera, (0, inicio, [inicio], 0))  # (f, nodo, camino, g)
    visitados = set()

    while frontera:
        f, actual, camino, g = heapq.heappop(frontera)

        if actual == meta:
            return camino, g

        if actual in visitados:
            continue

        visitados.add(actual)

        for vecino, costo in grafo.get(actual, []):
            if vecino not in visitados:
                nuevo_g = g + costo
                nuevo_f = nuevo_g + heuristica[vecino]
                heapq.heappush(frontera, (nuevo_f, vecino, camino + [vecino], nuevo_g))

    return None, float("inf")

# Grafo de ejemplo
grafo = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 1)],
    'D': [('G', 5)],
    'E': [('G', 1)],
    'F': [('G', 3)],
    'G': []
}

# Valores heurísticos estimados hacia la meta G
heuristica = {
    'A': 7,
    'B': 6,
    'C': 6,
    'D': 4,
    'E': 1,
    'F': 2,
    'G': 0
}

camino, costo = a_estrella(grafo, 'A', 'G', heuristica)

print("Camino encontrado:", camino)
print("Costo total:", costo)

