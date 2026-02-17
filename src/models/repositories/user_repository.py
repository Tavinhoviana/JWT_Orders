from sqlite3 import Connection
from werkzeug.security import generate_password_hash
from src.models.interface.user_repository import UserRepositoryInterface

class UserRepository(UserRepositoryInterface):
    def __init__(self, conn: Connection):
        self.__conn = conn

    def registry_user(self, username: str, password: str) -> None:
        cursor = self.__conn.cursor()

        hashed_password = generate_password_hash(password)

        cursor.execute(
            '''
            INSERT INTO users (username, password)
            VALUES (?, ?);
            ''',
            (username, hashed_password)
        )

        self.__conn.commit()

    def get_user_by_username(self, username: str) -> tuple[int, str, str]:
        cursor = self.__conn.cursor()
        cursor.execute(
            '''
            SELECT id, username, password
            FROM users
            WHERE username = ?;
            ''',
            (username,)
        )
        return cursor.fetchone()
