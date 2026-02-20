from typing import Dict
from abc import ABC, abstractmethod

class OrderListInterface(ABC):

    @abstractmethod
    def list_orders(self, user_id: int) -> Dict:
        pass
