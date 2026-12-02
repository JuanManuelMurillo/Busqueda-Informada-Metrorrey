from flask import Blueprint, current_app, jsonify, request

from app.search.cost import MAX_TRANSFER_PENALTY_MIN, transfer_penalty_km
from app.services.route_service import find_route

route_bp = Blueprint("route", __name__)


@route_bp.post("/route", strict_slashes=False)
def calculate_route():

    # 1 Validar petición recibida: La petición indica correctamente que se envía JSON
    if not request.is_json:
        return jsonify(error="La cabecera Content-Type debe ser application/json"), 415

    data = request.get_json(silent=True) or {}

    # 2 Valida el formato de data: El dato recibido debe ser un objeto de tipo dict
    if not isinstance(data, dict):
        return jsonify(error="El cuerpo de la petición debe ser un objeto JSON"), 400

    origin = data.get("origin")
    destination = data.get("destination")

    # 3 Valida el formato del contenido de data: Origen y destino deben existir y ser texto
    if not isinstance(origin, str) or not isinstance(destination, str):
        return jsonify(error="Los parámetros 'origin' y 'destination' deben ser texto"), 400

    # Se eliminan los espacios y se ponen en minusculas tanto origen como destino
    origin = origin.strip().lower()
    destination = destination.strip().lower()

    # 4 Valida el formato del contenido de data: Origen y destino no deben estar vacíos
    if not origin or not destination:
        return jsonify(error="Faltan los parámetros 'origin' y/o 'destination'"), 400

    # 5 Valida el contenido de origen y destino: Rechazar origen y destino idénticos
    if origin == destination:
        return jsonify(error="La estación de origen y destino no pueden ser la misma"), 400
    
    # Obtiene la instancia del grafo ya construida al arrancar la aplicación
    metro = current_app.config["METRO"]

    # 6 Valida el contenido de origen y destino: Origen y destino deben estar registrados como estaciones del metro.
    for station in (origin, destination):
        if station not in metro.stations:
            return jsonify(error=f"Estación no registrada: '{station}'"), 400
        
    # 7 Valida la penalización por transbordo (opcional, en minutos; 0 si no se indica).
    penalty_min = data.get("transfer_penalty", 0)
    if isinstance(penalty_min, bool) or not isinstance(penalty_min, (int, float)):
        return jsonify(error="El parámetro 'transfer_penalty' debe ser un número"), 400
    if not 0 <= penalty_min <= MAX_TRANSFER_PENALTY_MIN:
        return jsonify(
            error=f"El parámetro 'transfer_penalty' debe estar entre 0 y {MAX_TRANSFER_PENALTY_MIN} minutos"
        ), 400

    route = find_route(metro, origin, destination, transfer_penalty_km(penalty_min))

    # 8 Valida la ruta obtenida: Se indica al usuario en caso de que no exista ruta disponible
    if route is None:
        return jsonify(error="No existe una ruta disponible entre las estaciones indicadas"), 404

    return jsonify(route), 200
