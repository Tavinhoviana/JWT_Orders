from src.drivers.jwt_handler import JwtHandler
from src.views.http_types.http_request import HttpRequest
from src.errors.types.http_unauthorized import HttpUnauthorizedError

class AuthMiddleware:
    def __init__(self):
        self._jwt_handler = JwtHandler()

    def authenticate(self, http_request: HttpRequest) -> HttpRequest:
        print("\n" + "="*50)
        print("🔐 [AUTH MIDDLEWARE] Iniciando autenticação")
        
        # Verificar headers
        print(f"🔐 [AUTH MIDDLEWARE] Headers recebidos: {http_request.headers}")
        
        auth_header = http_request.headers.get("Authorization")
        print(f"🔐 [AUTH MIDDLEWARE] Auth header: '{auth_header}'")
        
        if not auth_header:
            print("🔴 [AUTH MIDDLEWARE] Header Authorization não encontrado")
            raise HttpUnauthorizedError("Missing or invalid token")
        
        if not auth_header.startswith("Bearer "):
            print(f"🔴 [AUTH MIDDLEWARE] Header não começa com 'Bearer '")
            raise HttpUnauthorizedError("Missing or invalid token")
        
        token = auth_header.split(" ")[1]
        print(f"🔐 [AUTH MIDDLEWARE] Token extraído: '{token[:20]}...'")
        
        try:
            token_data = self._jwt_handler.decode_token(token)
            print(f"🔐 [AUTH MIDDLEWARE] Token decodificado: {token_data}")
            
            http_request.user_id = token_data["user_id"]
            http_request.username = token_data["username"]
            
            print(f"🔐 [AUTH MIDDLEWARE] Autenticado: user_id={http_request.user_id}, username={http_request.username}")
            print("="*50 + "\n")
            return http_request
        except Exception as e:
            print(f"🔴 [AUTH MIDDLEWARE] Erro ao decodificar token: {e}")
            raise HttpUnauthorizedError("Invalid token")
