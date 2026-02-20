from src.models.interface.order_repository import OrderRepositoryInterface
from src.interfaces.order_list import OrderListInterface
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse

class OrderListController(OrderListInterface):
    def __init__(self, order_repository: OrderRepositoryInterface):
        self._order_repository = order_repository

    def list_orders(self, http_request: HttpRequest) -> HttpResponse:
        try:
            user_id = http_request.user_id
            
            if not user_id:
                return HttpResponse(
                    status_code=400,
                    body={"error": "User ID not found in token"}
                )
            
            orders = self._order_repository.get_orders_by_user_id(user_id)
            
            return HttpResponse(
                status_code=200,
                body={
                    "type": "ORDERS",
                    "count": len(orders),
                    "data": orders
                }
            )
            
        except Exception as e:
            return HttpResponse(
                status_code=500,
                body={"error": str(e)}
            )
