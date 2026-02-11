from . user_repository import UserRepository
from src.models.settings.db_connection_handler import db_connection_handler
from unittest.mock import Mock

class MockCursor:
    def __init__(self) -> None:
        self.execute = Mock()
        self.fetchone = Mock()

class MockConnection:
    def __init__(self):
        self.cursor = Mock(return_value=MockCursor()) 
        self.commit = Mock()

def test_registry():

    username = "Maria"
    password = "Silva"

    mock_connection = MockConnection()
    repo = UserRepository(mock_connection)

    repo.registry_user(username, password)

    cursor = mock_connection.cursor.return_value

    sql = cursor.execute.call_args[0][0]
    params = cursor.execute.call_args[0][1]

    assert "INSERT INTO users" in sql
    assert "(username, password)" in sql
    assert "VALUES" in sql

    assert params[0] == username
    assert params[1] != password
    assert isinstance(params[1], str)

    mock_connection.commit.assert_called_once()

def test_get_user_by_username():
    username = "Meu Nome"

    mock_connection = MockConnection()
    repo = UserRepository(mock_connection)

    repo.get_user_by_username(username)

    cursor = mock_connection.cursor.return_value

    assert "SELECT id, username, password" in cursor.execute.call_args[0][0]
    assert "FROM users" in cursor.execute.call_args[0][0]
    assert "WHERE username = ?" in cursor.execute.call_args[0][0]
    assert cursor.execute.call_args[0][1] == (username,)

    cursor.fetchone.assert_called_once()
