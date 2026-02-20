from src.drivers.password_handler import PasswordHandler

def test_hash_password():
    minha_senha = "minha_senha"
    password_handler = PasswordHandler()
    
    hashed_password = password_handler.hash_password(minha_senha)
    
    assert hashed_password != minha_senha
    assert isinstance(hashed_password, str)

def test_check_password():
    minha_senha = "minha_senha"
    password_handler = PasswordHandler()
    
    hashed = password_handler.hash_password(minha_senha)
    
    assert password_handler.check_password(minha_senha, hashed) is True
    assert password_handler.check_password("senha_errada", hashed) is False