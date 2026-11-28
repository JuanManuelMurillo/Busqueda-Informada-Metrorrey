from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__)

# GET /api/health: permite comprobar que la API está arrancada y responde
@health_bp.get("/health")
def health():
    return jsonify(status="ok"), 200
