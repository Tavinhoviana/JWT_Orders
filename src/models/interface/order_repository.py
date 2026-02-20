from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional

class OrderRepositoryInterface(ABC):
    
    @abstractmethod
    def create_order(self, user_id: int, description: str) -> Dict[str, Any]:
        pass
    
    @abstractmethod
    def get_orders_by_user_id(self, user_id: int) -> List[Dict[str, Any]]:
        pass
    
    @abstractmethod
    def get_order_by_id(self, order_id: int, user_id: int) -> Optional[Dict[str, Any]]:
        pass
