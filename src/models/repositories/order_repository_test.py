import pytest
from unittest.mock import Mock, patch
from src.models.repositories.order_repository import OrderRepository

class MockCursor:
    def __init__(self):
        self.execute = Mock()
        self.fetchone = Mock()
        self.fetchall = Mock()
        self.commit = Mock()

class MockConnection:
    def __init__(self):
        self.cursor = Mock(return_value=MockCursor())
        self.commit = Mock()

def test_create_order():
    user_id = 1
    description = "Pedido de teste"
    mock_order_data = (1, description, "2024-01-01 10:00:00", user_id)
    
    mock_connection = MockConnection()
    mock_cursor = mock_connection.cursor.return_value
    mock_cursor.fetchone.return_value = mock_order_data
    
    repo = OrderRepository(mock_connection)
    
    result = repo.create_order(user_id, description)
    
    mock_cursor.execute.assert_called_once()
    sql = mock_cursor.execute.call_args[0][0]
    params = mock_cursor.execute.call_args[0][1]
    
    assert "INSERT INTO orders" in sql
    assert "user_id, description, created_at" in sql
    assert params[0] == user_id
    assert params[1] == description
    
    mock_connection.commit.assert_called_once()
    mock_cursor.fetchone.assert_called_once()
    
    assert result["id"] == 1
    assert result["description"] == description
    assert result["user_id"] == user_id
    assert "created_at" in result

def test_get_orders_by_user_id():
    user_id = 1
    mock_orders = [
        (1, "Pedido 1", "2024-01-01 10:00:00", user_id),
        (2, "Pedido 2", "2024-01-02 11:00:00", user_id)
    ]
    
    mock_connection = MockConnection()
    mock_cursor = mock_connection.cursor.return_value
    mock_cursor.fetchall.return_value = mock_orders
    
    repo = OrderRepository(mock_connection)
    
    result = repo.get_orders_by_user_id(user_id)
    
    mock_cursor.execute.assert_called_once()
    sql = mock_cursor.execute.call_args[0][0]
    params = mock_cursor.execute.call_args[0][1]
    
    assert "SELECT id, description, created_at, user_id" in sql
    assert "FROM orders" in sql
    assert "WHERE user_id = ?" in sql
    assert params[0] == user_id
    
    mock_cursor.fetchall.assert_called_once()
    
    assert len(result) == 2
    assert result[0]["id"] == 1
    assert result[1]["id"] == 2
    assert result[0]["user_id"] == user_id

def test_get_order_by_id_success():
    order_id = 1
    user_id = 1
    mock_order = (order_id, "Pedido teste", "2024-01-01 10:00:00", user_id)
    
    mock_connection = MockConnection()
    mock_cursor = mock_connection.cursor.return_value
    mock_cursor.fetchone.return_value = mock_order
    
    repo = OrderRepository(mock_connection)
    
    result = repo.get_order_by_id(order_id, user_id)
    

    mock_cursor.execute.assert_called_once()
    sql = mock_cursor.execute.call_args[0][0]
    params = mock_cursor.execute.call_args[0][1]
    
    assert "SELECT id, description, created_at, user_id" in sql
    assert "FROM orders" in sql
    assert "WHERE id = ? AND user_id = ?" in sql
    assert params[0] == order_id
    assert params[1] == user_id
    
    mock_cursor.fetchone.assert_called_once()
    assert result["id"] == order_id
    assert result["user_id"] == user_id

def test_get_order_by_id_not_found():
    order_id = 999
    user_id = 1
    
    mock_connection = MockConnection()
    mock_cursor = mock_connection.cursor.return_value
    mock_cursor.fetchone.return_value = None
    
    repo = OrderRepository(mock_connection)
    
    result = repo.get_order_by_id(order_id, user_id)
    
    mock_cursor.execute.assert_called_once()
    mock_cursor.fetchone.assert_called_once()
    assert result is None
