from typing import Dict
from abc import ABC, abstractmethod

class OrderCreateInterface(ABC):
    @abstractmethod
    def create(self, user_id: int, description: str) -> Dict:
        pass
