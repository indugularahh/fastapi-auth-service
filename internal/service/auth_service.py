
from internal.repository.user_repository import UserRepository
from internal.utils.password_utils import hash_password, verify_password
from internal.utils.jwt_handler import create_token
from internal.logger.logger import get_logger

logger = get_logger("auth_service")

class AuthService:

    def __init__(self, repo: UserRepository):
        self.repo = repo

    def register(self, email, password):

        logger.info(f"Register attempt: {email}")

        existing = self.repo.find_by_email(email)

        if existing:
            logger.warning("User already exists")
            raise Exception("User already exists")

        hashed = hash_password(password)

        user = self.repo.create_user(email, hashed)

        logger.info(f"User registered: {email}")

        return create_token(user.email)

    def login(self, email, password):

        logger.info(f"Login attempt: {email}")

        user = self.repo.find_by_email(email)

        if not user:
            logger.warning("User not found")
            raise Exception("User not found")

        if not verify_password(password, user.password):
            logger.warning("Invalid password")
            raise Exception("Invalid credentials")

        logger.info(f"Login success: {email}")

        return create_token(user.email)
