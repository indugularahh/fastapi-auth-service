
from jose import jwt
from datetime import datetime, timedelta
from internal.config.config_loader import config

jwt_conf = config.get("jwt")

SECRET = jwt_conf["secret"]
ALGORITHM = jwt_conf["algorithm"]
EXPIRY = jwt_conf["expiry_minutes"]

def create_token(email: str):

    payload = {
        "sub": email,
        "exp": datetime.utcnow() + timedelta(minutes=EXPIRY)
    }

    token = jwt.encode(payload, SECRET, algorithm=ALGORITHM)

    return token
