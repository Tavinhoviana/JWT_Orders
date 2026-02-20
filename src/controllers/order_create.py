from typing import Dict
from src.models.interface.order_repository import OrderRepositoryInterface
from src.interfaces.order_create import OrderCreateInterface
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse

class OrderCreateController(OrderCreateInterface):
    def __init__(self, order_repository: OrderRepositoryInterface):
        self._order_repository = order_repository

    def create_order(self, http_request: HttpRequest) -> HttpResponse:
        user_id = http_request.user_id
        description = http_request.body.get("description")
        
        if not description:
            return HttpResponse(
                status_code=400,
                body={"error": "Description is required"}
            )
        
        order = self._order_repository.create_order(user_id, description)
        
        if not order:
            return HttpResponse(
                status_code=500,
                body={"error": "Failed to create order"}
            )
        
        return HttpResponse(
            status_code=201,
            body={
                "type": "ORDER",
                "count": 1,
                "data": {
                    "id": order["id"],
                    "description": order["description"],
                    "created_at": order["created_at"]
                }
            }
        )
