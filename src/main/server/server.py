from flask import Flask
from src.main.routes.clients import clients_route_bp
from src.main.routes.order import orders_route_bp

app = Flask(__name__)

app.register_blueprint(clients_route_bp)
app.register_blueprint(orders_route_bp)
