from flask import Flask

from src.models.settings.db_connection_handler import db_connection_handler

from src.main.routes.clients import clients_route_bp

app = Flask(__name__)

app.register_blueprint(clients_route_bp)
