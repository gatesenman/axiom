"""Passwords, session tokens, and encryption for stored API keys."""

from __future__ import annotations

import hashlib
import hmac
import os
import secrets

from cryptography.fernet import Fernet

from axiom.config import data_dir


def hash_password(password: str, salt: bytes | None = None) -> str:
    material = salt or secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), material, 200_000)
    return f"pbkdf2_sha256$200000${material.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        algorithm, rounds_s, salt_hex, digest_hex = stored.split("$", 3)
        rounds = int(rounds_s)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
    except ValueError:
        return False
    if algorithm != "pbkdf2_sha256":
        return False
    # A huge iteration count in a stored hash would stall the login path.
    if rounds < 1 or rounds > 500_000:
        return False
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, rounds)
    if len(digest) != len(expected):
        return False
    return hmac.compare_digest(digest, expected)


def new_token() -> str:
    return secrets.token_urlsafe(32)


def _fernet() -> Fernet:
    path = data_dir() / "secret.key"
    if path.exists():
        key = path.read_bytes().strip()
    else:
        key = Fernet.generate_key()
        path.write_bytes(key)
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass
    return Fernet(key)


def encrypt_secret(value: str) -> str:
    if not value:
        return ""
    return _fernet().encrypt(value.encode("utf-8")).decode("ascii")


def decrypt_secret(value: str) -> str:
    if not value:
        return ""
    try:
        return _fernet().decrypt(value.encode("ascii")).decode("utf-8")
    except Exception:
        return ""


def mask_secret(value: str) -> str:
    """UI hint that does not leak a long secret suffix."""
    if not value:
        return ""
    if len(value) <= 8:
        return "••••••••"
    return "••••" + value[-2:]
