from sqlite3 import Connection
from typing import Tuple, Optional
from src.models.interface.user_repository import UserRepositoryInterface

class UserRepository(UserRepositoryInterface):
    def __init__(self, conn: Connection):
        self._conn = conn

    def registry_user(self, username: str, password: str) -> None:
        print(f"🟢 [REGISTRY] Registrando usuário: {username}")
        cursor = self._conn.cursor()
        cursor.execute(
            'INSERT INTO users (username, password) VALUES (?, ?);',
            (username, password)
        )
        self._conn.commit()
        print(f"🟢 [REGISTRY] Usuário {username} registrado com sucesso!")

    def get_user_by_username(self, username: str) -> Optional[Tuple[int, str, str]]:
        print(f"🔵 [REPOSITORY] Buscando usuário: {username}")
        cursor = self._conn.cursor()
        cursor.execute(
            'SELECT id, username, password FROM users WHERE username = ?',
            (username,)
        )
        user = cursor.fetchone()
        print(f"🔵 [REPOSITORY] Resultado: {user}")
        return user
