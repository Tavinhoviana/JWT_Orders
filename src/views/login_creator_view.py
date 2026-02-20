from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.views.interfaces.view_interface import ViewInterface
from src.controllers.login_creator import LoginCreator
from src.errors.error_handler import handle_errors

class LoginCreatorView(ViewInterface):
    def __init__(self, controller: LoginCreator):
        self._controller = controller

    def handle(self, http_request: HttpRequest) -> HttpResponse:
        try:
            body = http_request.body
            username = body.get("username")
            password = body.get("password")
            
            response = self._controller.login(username, password)
            
            return HttpResponse(
                status_code=200,
                body=response
            )
        except Exception as exception:
            return handle_errors(exception)
