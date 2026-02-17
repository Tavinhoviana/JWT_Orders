from .user_register import UserRegister

class UserRepositoryMock:
        def __init__(self) -> None:
              self.registry_user_attributes = {}
        
        def registry_user(self, username: str, password: str) -> None:
             self.registry_user_attributes["username"] = username
             self.registry_user_attributes["password"] = password

def test_user_register():
    repository = UserRepositoryMock()
    controller = UserRegister(repository)

    username = "OlaMundo"
    password = "12345678"

    response = controller.registry(username, password)

    assert response["type"] == "User"
    assert response["username"] == username

    assert repository.registry_user_attributes["username"] == username
    assert repository.registry_user_attributes["password"] is not None
    assert repository.registry_user_attributes["password"] != password
