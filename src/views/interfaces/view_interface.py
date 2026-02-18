from abc import ABC, abstractmethod
from src.views.http_types.http_request import HTTPRequest
from src.views.http_types.http_response import HTTPResponse

class ViewInterface(ABC):

    @abstractmethod
    def handle(self, request: HTTPRequest) -> HTTPResponse:
        pass
