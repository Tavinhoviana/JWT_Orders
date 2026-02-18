from flask import Blueprint, jsonify, request
from src.views.http_types.http_request import HttpRequest

clients_route_bp = Blueprint("clients_routes", __name__)

@clients_route_bp.route("/clients/registry", methods=["POST"])
def registry_user():
    return jsonify({"message": "User registered successfully"})
