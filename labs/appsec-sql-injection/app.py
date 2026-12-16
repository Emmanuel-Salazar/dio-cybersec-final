"""
Laboratório AppSec — Versão CORRIGIDA (Consulta Parametrizada).

Este módulo demonstra a mitigação de SQL Injection (CWE-89) usando
consultas parametrizadas no SQLite e verificação segura de senha com hash.
Uso exclusivo para estudo em ambiente de laboratório local.
"""

from __future__ import annotations

import hashlib
import hmac
import os
import sqlite3


def hash_password(password: str, salt: bytes | None = None) -> str:
    """Gera um hash scrypt com salt aleatório no formato 'salt_hex:hash_hex'."""
    if salt is None:
        salt = os.urandom(16)
    digest = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return f"{salt.hex()}:{digest.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Verifica a senha informada comparando o hash em tempo constante."""
    try:
        salt_hex, expected_hex = stored_hash.split(":", maxsplit=1)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(expected_hex)
    except ValueError:
        return False

    candidate = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return hmac.compare_digest(candidate, expected)


def init_db(conn: sqlite3.Connection) -> None:
    """Cria a tabela de usuários de laboratório e insere um usuário de teste."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    existing = conn.execute(
        "SELECT 1 FROM users WHERE username = ?",
        ("alice",),
    ).fetchone()
    if existing is None:
        conn.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
            ("alice", hash_password("SenhaForte!2026"), "student"),
        )
    conn.commit()


def authenticate(
    conn: sqlite3.Connection,
    username: str,
    password: str,
) -> dict[str, object] | None:
    """
    Autentica usuário usando consulta SQL parametrizada (mitiga CWE-89).

    Os dados de entrada são passados como parâmetros separados ('?'),
    impedindo que caracteres especiais alterem a estrutura da query SQL.
    """
    if not isinstance(username, str) or not isinstance(password, str):
        return None

    clean_username = username.strip()
    if not clean_username or not password:
        return None

    cursor = conn.execute(
        "SELECT id, username, password_hash, role FROM users WHERE username = ?",
        (clean_username,),
    )
    row = cursor.fetchone()
    if row is None:
        return None

    user_id, db_username, password_hash, role = row
    if not verify_password(password, password_hash):
        return None

    return {"id": user_id, "username": db_username, "role": role}


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    init_db(connection)

    print("Teste legítimo:", authenticate(connection, "alice", "SenhaForte!2026"))
    print("Teste payload SQLi:", authenticate(connection, "' OR '1'='1", "qualquer"))
