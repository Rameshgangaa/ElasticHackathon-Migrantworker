from cryptography.fernet import Fernet
from app.core.config import get_settings

settings = get_settings()

# Generate a key: Fernet.generate_key()
# Store this securely in environment variables
fernet = Fernet(settings.encryption_key.encode())


def encrypt_data(data: str) -> str:
    """Encrypt sensitive data before storage."""
    return fernet.encrypt(data.encode()).decode()


def decrypt_data(encrypted_data: str) -> str:
    """Decrypt sensitive data after retrieval."""
    return fernet.decrypt(encrypted_data.encode()).decode()
