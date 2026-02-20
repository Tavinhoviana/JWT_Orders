from sqlite3 import Connection
from typing import Dict, Any, List
from src.models.interface.order_repository import OrderRepositoryInterface

class OrderRepository(OrderRepositoryInterface):
    def __init__(self, conn: Connection):
        self._conn = conn

    def create_order(self, user_id: int, description: str) -> Dict[str, Any]:
        cursor = self._conn.cursor()
        cursor.execute(
            '''
            INSERT INTO orders (user_id, description, created_at)
            VALUES (?, ?, datetime('now'))
            RETURNING id, description, created_at;
            ''',
            (user_id, description)
        )
        self._conn.commit()
        order = cursor.fetchone()
        
        if order:
            return {
                "id": order[0],
                "description": order[1],
                "created_at": order[2]
            }
        return None
