from app.routes.health import health_bp
from app.routes.routes import route_bp

from flask import Flask, jsonify
from werkzeug.exceptions import MethodNotAllowed, NotFound  #importaciones para generar respuestas de error

BLUEPRINTS = (health_bp, route_bp) # Se agrupan en un mismo objeto 

def register_blueprints(app: Flask) -> None:

    # Asocia cada blueprint a la aplicación con el prefijo común '/api'
    for bp in BLUEPRINTS:
        app.register_blueprint(bp, url_prefix="/api")

    # 1 Intercepta rutas no existentes
    @app.errorhandler(NotFound)
    def handle_not_found(_error):  # Flask exige el parámetro, de ahí el guión bajo
        return jsonify(error="Endpoint no encontrado"), 404

    # 2 Intercepta métodos no válidos en rutas que ya existen
    @app.errorhandler(MethodNotAllowed)
    def handle_method_not_allowed(error):
        # Se mantiene la cabecera Allow (métodos permitidos)
        headers = {"Allow": ", ".join(error.valid_methods or [])}
        return jsonify(error="Método HTTP no permitido para esta ruta"), 405, headers
