from typing import Dict
from src.models.interface.user_repository import UserRepositoryInterface
from src.drivers.password_handler import PasswordHandler
from src.drivers.jwt_handler import JwtHandler
from .interfaces.login_creator import LoginCreatorInterface

class LoginCreator(LoginCreatorInterface):
    def __init__(self, user_repository: UserRepositoryInterface) -> None:
        self._user_repository = user_repository
        self._password_handler = PasswordHandler()
        self._jwt_handler = JwtHandler()

    def login(self, username: str, password: str) -> Dict:
        user = self._user_repository.get_user_by_username(username)
        
        if not user:
            raise Exception("User not found")
        
        user_id, _, hashed_password = user
        
        if not self._password_handler.check_password(password, hashed_password):
            raise Exception("Invalid password")
        
        token = self._jwt_handler.create_token({"user_id": user_id, "username": username})
        
        return {
            "type": "Login",
            "count": 1,
            "username": username,
            "access_token": token
        }
