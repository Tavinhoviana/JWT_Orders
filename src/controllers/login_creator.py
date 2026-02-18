from typing import Dict, Tuple
from src.models.interface.user_repository import UserRepositoryInterface
from src.drivers.jwt_handler import JWTHandler
from src.drivers.password_handler import PasswordHandler
from src.errors.types.http_not_found import HttpNotFoundError
from src.errors.types.http_bad_request import HttpBadRequestError
from .interfaces.login_creator import LoginCreatorInterface

class LoginCreator(LoginCreatorInterface):
    def __init__(self, user_repository: UserRepositoryInterface) -> None:
        self.__user_repository = user_repository
        self.__jwt_handler = JWTHandler()
        self.__password_handler = PasswordHandler()

    def create(self, username: str, password: str) -> Dict:
        user = self.find_user(username)
        user_id = user[0]
        hashed_password = user[2]

        self.verify_correct_password(password, hashed_password)
        token = self.create_jwt_token(user_id)
        return self.__format_response(username, token)

    def find_user(self, username: str) -> Tuple[int, str, str]:
        user = self.__user_repository.get_user_by_username(username)
        if not user:
            raise HttpNotFoundError('User not found')
        
        return user

    def verify_correct_password(self, password: str, hashed_password: str) -> None:
        is_passowrd_correct = self.__password_handler.check_password(password, hashed_password)
        if not is_passowrd_correct:
            raise HttpBadRequestError('Incorrect password')

    def create_jwt_token(self, user_id: int) -> str:
        payload = {
            'user_id': user_id
        }
        token = self.__jwt_handler.create_jwt_token(payload)
        return token

    def __format_response(self, username: str, token: str) -> Dict:
        return {
            'access': True,
            'username': username,
            "token": token
        }
