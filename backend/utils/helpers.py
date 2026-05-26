import hashlib
import hmac
import warnings

from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

def hash_password(password):
    """Hash a password for storage"""
    return generate_password_hash(password, method="pbkdf2:sha256")

def verify_password(password_hash, password):
    """Verify a password against its hash"""
    if not password_hash:
        return False

    method = password_hash.split("$", 1)[0].split(":", 1)[0].lower()
    if method not in {"pbkdf2", "scrypt", "plain"}:
        return verify_legacy_password_hash(password_hash, password)

    try:
        return check_password_hash(password_hash, password)
    except TypeError as error:
        if "digestmod" not in str(error):
            raise

        return verify_legacy_password_hash(password_hash, password)

def verify_legacy_password_hash(password_hash, password):
    """Verify hashes created by older Werkzeug SHA methods."""
    try:
        method, salt, hash_value = password_hash.split("$", 2)
    except ValueError:
        return False

    method = method.split(":", 1)[0].lower()
    hash_function = getattr(hashlib, method, None)

    if hash_function is None:
        return False

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        candidate = hmac.new(
            salt.encode("utf-8"),
            password.encode("utf-8"),
            hash_function,
        ).hexdigest()

    return hmac.compare_digest(candidate, hash_value)

def get_current_timestamp():
    """Get current timestamp"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
