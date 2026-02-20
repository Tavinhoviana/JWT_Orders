from sqlite3 import Connection
from src.models.interface.user_repository import UserRepositoryInterface
from src.drivers.password_handler import PasswordHandler

class UserRepository(UserRepositoryInterface):
    def __init__(self, conn: Connection):
        self._conn = conn
        self._password_handler = PasswordHandler()

    def registry_user(self, username: str, password: str) -> None:
        cursor = self._conn.cursor()
        
        hashed_password = self._password_handler.hash_password(password)
        
        cursor.execute(
            'INSERT INTO users (username, password) VALUES (?, ?);',
            (username, hashed_password)
        )
        self._conn.commit()

    def get_user_by_username(self, username: str) -> tuple[int, str, str]:
        cursor = self._conn.cursor()
        cursor.execute(
            'SELECT id, username, password FROM users WHERE username = ?',
            (username,)
        )
        user = cursor.fetchone()
        return user
