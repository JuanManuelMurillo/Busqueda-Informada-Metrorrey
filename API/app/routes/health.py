from flask import Blueprint, current_app, jsonify

health_bp = Blueprint("health", __name__)

# GET /api/health: permite comprobar que la API está arrancada y responde
@health_bp.get("/health", strict_slashes=False)
def health():

    # Validar la inicialización del grafo del metro
    if "METRO" not in current_app.config:
            return jsonify(status="error", detail= "Grafo del metro no cargado"), 503
    
    return jsonify(status="ok"), 200
