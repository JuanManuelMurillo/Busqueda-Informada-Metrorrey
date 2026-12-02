from app.search.a_star import a_star


# Calcula la ruta óptima entre dos estaciones y la devuelve en el formato que espera el front
def find_route(metro, origin, destination, transfer_penalty_km=0.0):
    result = a_star(metro, origin, destination, transfer_penalty_km)

    # A* devuelve None si no hay camino entre las estaciones
    if result is None:
        return None

    return {
        "stations": result["stations"],
        "distance_km": result["distance"],   # Distancia real que se muestra al usuario
        "transfers": result["transfers"],
        "cost": result["cost"],              # Coste minimizado por A* (km + penalizaciones)
    }