from unittest.mock import Mock, patch
from src.controllers.user_register import UserRegister
from src.drivers.password_handler import PasswordHandler

class UserRepositoryMock:
    def registry_user(self, username: str, password: str) -> None:
        print(f"✅ MOCK: registry_user chamado com {username}, {password}")

def test_user_register():
    print("\n" + "🚀"*30)
    print("🚀 INÍCIO DO TESTE")
    print("🚀"*30)
    
    repository = UserRepositoryMock()
    
    mock_password_handler = Mock(spec=PasswordHandler)
    mock_password_handler.hash_password.return_value = "hashed_password_123"
    
    print(f"📝 Mock criado: {mock_password_handler}")
    print(f"📝 mock_password_handler.hash_password: {mock_password_handler.hash_password}")
    
    print("\n🎯 Aplicando patch...")
    with patch('src.controllers.user_register.PasswordHandler', return_value=mock_password_handler) as mock_patch:
        print(f"🎯 Patch aplicado: {mock_patch}")
        print(f"🎯 Criando controller...")
        
        controller = UserRegister(repository)
        print(f"🎯 Controller criado: {controller}")
        
        username = "OlaMundo"
        password = "12345678"
        
        print(f"\n🎯 Chamando registry com {username}, {password}")
        response = controller.registry(username, password)
        print(f"🎯 Response: {response}")
    
    print("\n✅ Verificando asserções...")
    assert response["type"] == "User"
    assert response["username"] == username
    mock_password_handler.hash_password.assert_called_once_with(password)
    print("✅ Teste passou!")
    print("🚀"*30)
