from typing import Dict
import jwt
from datetime import datetime, timedelta, timezone

class JWTHandler:
    def create_jwt_token(self, body: Dict = {}) -> str:
        token = jwt.encode(
            payload={
                "exp": datetime.now(timezone.utc) + timedelta(minutes=1),
                "email": body.get("email", "otavio_vms@hotmail.com"),
                **body
            },
            key="minhaChave",
            algorithm="HS256"
        )
        return token
    
    def decode_jwt_token(self, token: str) -> Dict:
        token_information = jwt.decode(
            token, 
            key="minhaChave", 
            algorithms=["HS256"]
        )
        return token_information
