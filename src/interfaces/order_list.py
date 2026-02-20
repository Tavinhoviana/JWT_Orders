from abc import ABC, abstractmethod
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse

class OrderListInterface(ABC):
    @abstractmethod
    def list_orders(self, http_request: HttpRequest) -> HttpResponse:
        pass
