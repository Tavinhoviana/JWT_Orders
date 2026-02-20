from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.views.interfaces.view_interface import ViewInterface
from src.controllers.order_create import OrderCreateController
from src.main.middlewares.auth_middlewares import AuthMiddleware
from src.errors.error_handler import handle_errors

class OrderCreateView(ViewInterface):
    def __init__(self, controller: OrderCreateController):
        self._controller = controller
        self._auth_middleware = AuthMiddleware()  # ← LINHA ADICIONADA

    def handle(self, http_request: HttpRequest) -> HttpResponse:
        try:
            # Autenticar o usuário
            authenticated_request = self._auth_middleware.authenticate(http_request)
            
            # Executar o controller
            response = self._controller.create_order(authenticated_request)
            
            return response
        except Exception as exception:
            return handle_errors(exception)