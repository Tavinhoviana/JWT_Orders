from abc import ABC, abstractmethod
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse

class OrderCreateInterface(ABC):
    
    @abstractmethod
    def create_order(self, http_request: HttpRequest) -> HttpResponse:
        pass
