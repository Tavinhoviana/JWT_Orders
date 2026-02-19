from sqlite3 import Connection
from typing import List, Dict, Any
from src.models.interface.order_repository import OrderRepositoryInterface

class OrderRepository(OrderRepositoryInterface):
    def __init__(self, conn: Connection) -> None:
        self._conn = conn

    def create_order(self, user_id: int, description: str) -> Dict[str, Any]:
        cursor = self._conn.cursor()
        
        cursor.execute(
            '''
            INSERT INTO orders 
            (user_id, description, created_at) 
            VALUES (?, ?, datetime('now'))
            RETURNING id, description, created_at, user_id;
            ''',
            (user_id, description)
        )
        
        self._conn.commit()
        order = cursor.fetchone()
        
        return {
            "id": order[0],
            "description": order[1],
            "created_at": order[2],
            "user_id": order[3]
        }

    def get_orders_by_user_id(self, user_id: int) -> List[Dict[str, Any]]:
        cursor = self._conn.cursor()
        
        cursor.execute(
            '''
            SELECT id, description, created_at, user_id
            FROM orders
            WHERE user_id = ?
            ORDER BY created_at DESC;
            ''',
            (user_id,)
        )
        
        orders = cursor.fetchall()
        
        return [
            {
                "id": order[0],
                "description": order[1],
                "created_at": order[2],
                "user_id": order[3]
            }
            for order in orders
        ]

    def get_order_by_id(self, order_id: int, user_id: int) -> Dict[str, Any]:
        cursor = self._conn.cursor()
        
        cursor.execute(
            '''
            SELECT id, description, created_at, user_id
            FROM orders
            WHERE id = ? AND user_id = ?;
            ''',
            (order_id, user_id)
        )
        
        order = cursor.fetchone()
        
        if not order:
            return None
            
        return {
            "id": order[0],
            "description": order[1],
            "created_at": order[2],
            "user_id": order[3]
        }
