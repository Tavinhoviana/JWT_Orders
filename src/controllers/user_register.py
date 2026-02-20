from typing import Dict
from src.models.interface.user_repository import UserRepositoryInterface
from src.drivers.password_handler import PasswordHandler
from .interfaces.user_register import UserRegisterInterface

class UserRegister(UserRegisterInterface):
    def __init__(self, user_repository: UserRepositoryInterface) -> None:
        print("="*50)
        print("🔵 INIT UserRegister - INÍCIO")
        print(f"🔵 user_repository recebido: {user_repository}")
        self._user_repository = user_repository
        print("🔵 Antes de criar PasswordHandler")
        self._password_handler = PasswordHandler()
        print(f"🔵 PasswordHandler criado: {self._password_handler}")
        print(f"🔵 Tipo do PasswordHandler: {type(self._password_handler)}")
        print("🔵 INIT UserRegister - FIM")
        print("="*50)

    def registry(self, username: str, password: str) -> Dict:
        print("="*50)
        print(f"🔵 registry chamado com username: {username}, password: {password}")
        print("🔵 Antes de _hash_password")
        hashed_password = self._hash_password(password)
        print(f"🔵 Depois de _hash_password, resultado: {hashed_password}")
        print("🔵 Antes de _registry_new_user")
        self._registry_new_user(username, hashed_password)
        print("🔵 Depois de _registry_new_user")
        response = self._format_response(username)
        print(f"🔵 Response: {response}")
        print("="*50)
        return response

    def _hash_password(self, password: str) -> str:
        print("-"*30)
        print(f"🟡 _hash_password chamado com password: {password}")
        print(f"🟡 self._password_handler: {self._password_handler}")
        print(f"🟡 self._password_handler.hash_password existe? {hasattr(self._password_handler, 'hash_password')}")
        if hasattr(self._password_handler, 'hash_password'):
            print("🟡 Chamando hash_password...")
            result = self._password_handler.hash_password(password)
            print(f"🟡 hash_password retornou: {result}")
        else:
            print("🟡 ERRO: hash_password NÃO EXISTE!")
            result = "ERROR"
        print("-"*30)
        return result

    def _registry_new_user(self, username: str, hashed_password: str) -> None:
        print(f"🟢 _registry_new_user chamado com: {username}, {hashed_password}")
        print(f"🟢 Chamando registry_user no repositório...")
        self._user_repository.registry_user(username, hashed_password)
        print("🟢 registry_user executado")

    def _format_response(self, username: str) -> Dict:
        return {
            "type": "User",
            "count": 1,
            "username": username
        }
