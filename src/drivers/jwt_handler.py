import jwt
from datetime import datetime, timedelta
from src.configs.jwt_configs import jwt_configs

class JwtHandler:
    def create_token(self, data: dict) -> str:
        expiration = datetime.utcnow() + timedelta(minutes=jwt_configs["expiration_minutes"])
        payload = {**data, "exp": expiration}
        return jwt.encode(payload, jwt_configs["secret_key"], algorithm=jwt_configs["algorithm"])
    
    def decode_token(self, token: str) -> dict:
        return jwt.decode(token, jwt_configs["secret_key"], algorithms=[jwt_configs["algorithm"]])