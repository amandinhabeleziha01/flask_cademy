import os
from flask import Flask, render_template
from dotenv import load_dotenv



# Cargar variables de entorno
load_dotenv()

def create_app():
    app = Flask(__name__, template_folder="templates")

    # Configuración básica
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

    # Configuración de la base de datos
    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")
    db_host = os.getenv("DB_HOST")
    db_port = os.getenv("DB_PORT")
    db_name = os.getenv("DB_NAME")

    app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


    # Ruta principal

#if __name__ == "__main__":
    #app = create_app()
    #app.run(debug=True)