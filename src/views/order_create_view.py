from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.views.interfaces.view_interface import ViewInterface
from src.controllers.order_create import OrderCreateController
from src.errors.error_handler import handle_errors

class OrderCreateView(ViewInterface):
    def __init__(self, controller: OrderCreateController):
        self._controller = controller

    def handle(self, http_request: HttpRequest) -> HttpResponse:
        try:
            authenticated_request = self._auth_middleware.authenticate(http_request)
            
            response = self._controller.create_order(authenticated_request)
            
            return response
        except Exception as exception:
            return handle_errors(exception)
