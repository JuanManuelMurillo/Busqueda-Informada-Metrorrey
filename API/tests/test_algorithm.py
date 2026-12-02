import heapq  # Cola de prioridad 
import math  

import pytest

from app.search.a_star import a_star
from app.search.cost import transfer_penalty_km
from app.search.heuristic import heuristic


# Implementación del algoritmo de Dijkstra 
def dijkstra(metro, origin, destination, transfer_penalty_km=0.0):
    # Distancia mínima encontrada hasta cada nodo (estación, línea)
    distance = {}
    # Cola de prioridad 
    frontera = []
    # Conjunto de nodos ya visitados
    visited = set()

    # Todos los andenes posibles de la estación de origin tienen coste inicial 0.0.
    for node in metro.nodes_of(origin):
        distance[node] = 0.0
        heapq.heappush(frontera, (0.0, node))

    while frontera:
        current_dist, node = heapq.heappop(frontera)

        if node in visited:
            continue
        if node[0] == destination:
            return current_dist

        visited.add(node)

        # Se recorren los vecinos conectados 
        for neighbor, cost in metro.neighbors(node):
            # Arista de transbordo: se suma la penalización, igual que en A*
            if neighbor[0] == node[0]:
                cost += transfer_penalty_km
            new_dist = current_dist + cost
            # Se actualiza la distancia si hay camino mas corto
            if new_dist < distance.get(neighbor, math.inf):
                distance[neighbor] = new_dist
                heapq.heappush(frontera, (new_dist, neighbor))

    # No existe camino posible al llegar a este punto
    return None

# Recorre el grafo y guarda el coste en km de cada tramo entre dos estaciones consecutivas
def section_cost(metro):
    costs = {}
    for node, edges in metro.graph.items():
        station = node[0]  
        for node_neighbor, cost in edges:
            station_vecina = node_neighbor[0]  
            if station != station_vecina:
                costs[(station, station_vecina)] = cost
    return costs

# Genera una lista con todas las parejas posibles (origen, destino) de estaciones distintas
def pairs_station(metro):
    pairs = []
    for origin in metro.stations:
        for destination in metro.stations:
            # Excluimos los trayectos donde origen y destino son la misma estación
            if origin != destination:
                pairs.append((origin, destination))
    return pairs

# Comprueba que pairs_Station funciona correctamente con nuestro grafo
def test_number_pairs(metro):
    assert len(metro.stations) == 38
    assert len(pairs_station(metro)) == 1406

# Comprueba que A* devuelve el mismo coste que Dijkstra
def test_equals(metro):
    for origin, destination in pairs_station(metro):
        cost_dijkstra = dijkstra(metro, origin, destination)
        res = a_star(metro, origin, destination)

        assert res is not None, f"A* no encontró camino entre {origin} y {destination}"
        assert cost_dijkstra is not None, f"Dijkstra no encontró camino entre {origin} y {destination}"

        # Comprobación de costes dejando un margen de redondeo
        assert abs(res["cost"] - cost_dijkstra) < 1e-6, (
            f"cost distinto en {origin} -> {destination}: "
            f"A*={res['cost']}, Dijkstra={cost_dijkstra}"
        )

# Comprueba que el res de A* es válido
def test_a_valid_path(metro):
    sec_cost = section_cost(metro)

    for origin, destination in pairs_station(metro):
        res = a_star(metro, origin, destination)
        assert res is not None, f"A* no encontró camino entre {origin} y {destination}"

        stations = res["stations"]

        # 1. La ruta empieza en el origin y termina en el destino
        assert stations[0] == origin
        assert stations[-1] == destination

        # 2. No hay ciclos en la ruta
        assert len(stations) == len(set(stations)), f"Hay estaciones repetidas en {stations}"

        # 3. Verifiacion de la ruta
        total_cost = 0.0
        for i in range(len(stations) - 1):
            tramo = (stations[i], stations[i + 1])
            assert tramo in sec_cost, f"Tramo inexistente entre paradas no consecutivas: {tramo}"
            total_cost += sec_cost[tramo]

        # 4. La suma de los tramos coincide con el coste total calculado por A*
        assert abs(total_cost - res["cost"]) < 1e-6

# Comprueba que la estimacion de distancia de Heuristic no sea mayor a la distancia real
def test_heuristic_admissible(metro):
    for origin, destination in pairs_station(metro):
        cost_real = dijkstra(metro, origin, destination)
        assert cost_real is not None, f"Dijkstra no encontró camino entre {origin} y {destination}"
        
        for node in metro.nodes_of(origin):
            h = heuristic(node, destination, metro.coords)
            assert h <= cost_real + 1e-6

# Comprueba que la la estimación varíe coherentemente al pasar a la siguiente estación
# Se aplica la propiedad matemática de Desigualdad Triangular
def test_heuristic_consistent(metro):
    for destination in metro.stations:
        for node, edges in metro.graph.items():
            h_actual = heuristic(node, destination, metro.coords)
            for neighbor, cost in edges:
                h_neighbor = heuristic(neighbor, destination, metro.coords)
                assert h_actual <= cost + h_neighbor + 1e-6

# Comprueba que A* sigue siendo óptimo con distintas penalizaciones por transbordo
@pytest.mark.parametrize("minutes", [1, 5, 10, 30])
def test_equals_with_penalty(metro, minutes):
    penalty = transfer_penalty_km(minutes)

    for origin, destination in pairs_station(metro):
        res = a_star(metro, origin, destination, penalty)
        cost_dijkstra = dijkstra(metro, origin, destination, penalty)

        assert abs(res["cost"] - cost_dijkstra) < 1e-6, f"{origin} -> {destination} con {minutes} min"
        # El coste es la distancia recorrida más la penalización de cada transbordo
        assert abs(res["cost"] - (res["distance"] + res["transfers"] * penalty)) < 1e-6


# Comprueba que la penalización hace que A* prefiera rutas con menos transbordos
def test_penalty_changes_route(metro):
    sin_penalizacion = a_star(metro, "parque-fundidora", "padre-mier")
    con_penalizacion = a_star(metro, "parque-fundidora", "padre-mier", transfer_penalty_km(3))

    # Sin penalización: ruta más corta por L3 y L2, con 2 transbordos
    assert sin_penalizacion["transfers"] == 2
    # Con 5 minutos por transbordo: ruta algo más larga por L1 y L2, con 1 transbordo
    assert con_penalizacion["transfers"] == 1
    assert con_penalizacion["distance"] > sin_penalizacion["distance"]