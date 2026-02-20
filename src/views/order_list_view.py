from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.views.interfaces.view_interface import ViewInterface
from src.controllers.order_list import OrderListController
from src.main.middlewares.auth_middlewares import AuthMiddleware
from src.errors.error_handler import handle_errors

class OrderListView(ViewInterface):
    def __init__(self, controller: OrderListController):
        self._controller = controller
        self._auth_middleware = AuthMiddleware()

    def handle(self, http_request: HttpRequest) -> HttpResponse:
        try:
            # Autenticar o usuário
            authenticated_request = self._auth_middleware.authenticate(http_request)
            
            # Executar o controller
            response = self._controller.list_orders(authenticated_request)
            
            return response
        except Exception as exception:
            return handle_errors(exception)
