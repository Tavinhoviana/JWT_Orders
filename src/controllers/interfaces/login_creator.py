from abc import ABC, abstractmethod
from typing import Dict

class LoginCreatorInterface(ABC):
    @abstractmethod
    def login(self, username: str, password: str) -> Dict:
        pass
