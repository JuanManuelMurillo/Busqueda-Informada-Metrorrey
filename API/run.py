from app import create_app

# Se crea la aplicación Flask
app = create_app()

# El servidor se arranca únicamente al ejecutar este archivo
if __name__ == "__main__":
    app.run(host=app.config["HOST"], port=app.config["PORT"], debug=app.config["DEBUG"])
