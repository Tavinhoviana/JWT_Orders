from sqlite3 import Connection
from typing import Dict, Any, List, Optional
from src.models.interface.order_repository import OrderRepositoryInterface

class OrderRepository(OrderRepositoryInterface):
    def __init__(self, conn: Connection):
        self._conn = conn

    def create_order(self, user_id: int, description: str) -> Dict[str, Any]:
        print(f"🟢 [ORDER REPO] Criando pedido para user_id: {user_id}")
        cursor = None
        try:
            cursor = self._conn.cursor()
            
            # Primeiro INSERT, depois SELECT separado (RETURNING pode causar problemas)
            cursor.execute(
                '''
                INSERT INTO orders (user_id, description, created_at)
                VALUES (?, ?, datetime('now'));
                ''',
                (user_id, description)
            )
            self._conn.commit()
            
            # Buscar o pedido recém-criado
            cursor.execute(
                '''
                SELECT id, description, created_at, user_id
                FROM orders
                WHERE id = last_insert_rowid();
                '''
            )
            order = cursor.fetchone()
            
            if order:
                return {
                    "id": order[0],
                    "description": order[1],
                    "created_at": order[2],
                    "user_id": order[3]
                }
            return None
        except Exception as e:
            print(f"🔴 [ORDER REPO] Erro: {e}")
            self._conn.rollback()
            raise e
        finally:
            if cursor:
                cursor.close()

    def get_orders_by_user_id(self, user_id: int) -> List[Dict[str, Any]]:
        print(f"🔵 [ORDER REPO] Buscando pedidos do user_id: {user_id}")
        cursor = None
        try:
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
        finally:
            if cursor:
                cursor.close()

    def get_order_by_id(self, order_id: int, user_id: int) -> Optional[Dict[str, Any]]:
        print(f"🔵 [ORDER REPO] Buscando pedido id: {order_id} do user_id: {user_id}")
        cursor = None
        try:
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
            
            if order:
                return {
                    "id": order[0],
                    "description": order[1],
                    "created_at": order[2],
                    "user_id": order[3]
                }
            return None
        finally:
            if cursor:
                cursor.close()