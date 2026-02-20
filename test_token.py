from src.drivers.jwt_handler import JwtHandler

# Cole o token que você recebeu do login
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjo3LCJ1c2VybmFtZSI6IkpvYW8iLCJleHAiOjE3NzE2MDUzNzl9.TGwqHAmDYLvihLGFM1SWbdLrt2vxkKeE6CcvMRO_-1U"

handler = JwtHandler()
try:
    decoded = handler.decode_token(token)
    print("✅ Token válido!")
    print("Dados:", decoded)
except Exception as e:
    print("❌ Token inválido!")
    print("Erro:", e)