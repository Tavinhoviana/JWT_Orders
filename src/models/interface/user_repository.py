from abc import ABC, abstractmethod
from typing import Tuple, Optional

class UserRepositoryInterface(ABC):
    
    @abstractmethod
    def registry_user(self, username: str, password: str) -> None:
        pass
    
    @abstractmethod
    def get_user_by_username(self, username: str) -> Optional[Tuple[int, str, str]]:
        pass
