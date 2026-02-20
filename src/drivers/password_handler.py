import bcrypt

class PasswordHandler:
    def hash_password(self, password: str) -> str:
        """Hashear a senha"""
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    def check_password(self, password: str, hashed_password: str) -> bool:
        """Verificar a senha"""
        return bcrypt.checkpw(
            password.encode('utf-8'),
            hashed_password.encode('utf-8')
        )
