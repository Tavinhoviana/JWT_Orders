import os

jwt_infos = {
    "KEY": os.getenv("KEY", "dev_secret_key"),          # se não existir, usa "dev_secret_key"
    "ALGORITHM": os.getenv("ALGORITHM", "HS256"),       # se não existir, usa HS256
    "JWT_HOURS": os.getenv("JWT_HOURS", "1")            # se não existir, usa 1 hora
}
