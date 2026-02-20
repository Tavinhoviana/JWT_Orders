from .jwt_handler import JwtHandler  

def test_jwt_handle():
    jwt_handler = JwtHandler()
    body = {
        "username": "otavio",
        "email": "sei la"
    }

    token = jwt_handler.create_token(body)
    token_informations = jwt_handler.decode_token(token)

    assert token is not None
    assert isinstance(token, str)
    assert token_informations["username"] == body["username"]
    assert token_informations["email"] == body["email"]
