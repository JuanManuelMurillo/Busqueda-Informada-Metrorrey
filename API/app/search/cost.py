from app.search.heuristic import haversine_km
# Velocidad media de los trenes de Metrorrey (km/h)
AVERAGE_SPEED_KMH = 30

# Límite de la penalización por transbordo que se acepta en la API (minutos)
MAX_TRANSFER_PENALTY_MIN = 30

# Coste de un tramo: longitud (km) de la vía entre dos estaciones consecutivas de una línea.
def segment_cost(segment, coords):
    straight = haversine_km(coords[segment["from"]], coords[segment["to"]])
    return max(segment["km"], straight)

# Penalización de un transbordo en km equivalentes
def transfer_penalty_km(minutes):
    return minutes * AVERAGE_SPEED_KMH / 60