from flask import Blueprint, current_app, jsonify, request

from app.services.route_service import find_route

route_bp = Blueprint("route", __name__)


@route_bp.post("/route")
def calculate_route():
    data = request.get_json(silent=True) or {}

    origin = data.get("origin")
    destination = data.get("destination")

    # Valida el formato: Origen y destino deben existir, deberían ser texto y no estar vacíos
    if not isinstance(origin, str) or not isinstance(destination, str) or not origin or not destination:
        return jsonify(error="Faltan los parámetros 'origin' y/o 'destination'"), 400

    # Se construye el grafo del metro al arrancar la aplicación
    metro = current_app.config["METRO"]

    # Valida el contenido de la peticion: Origen y destino deben estar registrados como estaciones del metro.
    for station in (origin, destination):
        if station not in metro.stations:
            return jsonify(error=f"Estación no registrada: '{station}'"), 400
        
    route = find_route(metro, origin, destination)

    return jsonify(route), 200
