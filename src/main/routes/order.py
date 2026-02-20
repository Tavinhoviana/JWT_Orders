from flask import Blueprint, jsonify, request
from src.views.http_types.http_request import HttpRequest
from src.main.composer.order_create_composer import order_create_composer
from src.main.composer.order_list_composer import order_list_composer
from src.errors.error_handler import handle_errors

orders_route_bp = Blueprint("orders_routes", __name__)

@orders_route_bp.route("/create/orders", methods=["POST"])
def create_order():
    try:
        http_request = HttpRequest(
            body=request.json,
            headers=dict(request.headers)
        )
        http_response = order_create_composer().handle(http_request)
        return jsonify(http_response.body), http_response.status_code
    except Exception as exception:
        http_response = handle_errors(exception)
        return jsonify(http_response.body), http_response.status_code

@orders_route_bp.route("/list/orders", methods=["GET"])
def list_orders():
    try:
        http_request = HttpRequest(
            headers=dict(request.headers)
        )
        http_response = order_list_composer().handle(http_request)
        return jsonify(http_response.body), http_response.status_code
    except Exception as exception:
        http_response = handle_errors(exception)
        return jsonify(http_response.body), http_response.status_code
