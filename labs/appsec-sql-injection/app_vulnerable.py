"""
Laboratório AppSec — Versão INTENCIONALMENTE VULNERÁVEL (Apenas Estudo).

ATENÇÃO: Este arquivo contém uma falha proposital de SQL Injection (CWE-89)
por concatenação direta de entrada do usuário na query SQL.
Use exclusivamente em ambiente de laboratório local para praticar análise
e validação de mitigação com o DIO Agent. Nunca use em produção.
"""

from __future__ import annotations

import sqlite3


def init_db(conn: sqlite3.Connection) -> None:
    """Cria tabela de usuários de laboratório para demonstração da falha."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    existing = conn.execute(
        "SELECT 1 FROM users WHERE username = 'alice'"
    ).fetchone()
    if existing is None:
        conn.execute(
            "INSERT INTO users (username, password, role) "
            "VALUES ('alice', 'SenhaForte!2026', 'student')"
        )
    conn.commit()


def authenticate(
    conn: sqlite3.Connection,
    username: str,
    password: str,
) -> dict[str, object] | None:
    """
    Autentica usuário concatenando entrada diretamente no SQL (VULNERÁVEL).

    Falha: um payload como "' OR '1'='1" altera a lógica da cláusula WHERE
    e permite bypass de autenticação sem conhecer a senha.
    """
    query = (
        "SELECT id, username, role FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    row = conn.execute(query).fetchone()
    if row is None:
        return None
    return {"id": row[0], "username": row[1], "role": row[2]}


if __name__ == "__main__":
    connection = sqlite3.connect(":memory:")
    init_db(connection)

    print("Login válido:", authenticate(connection, "alice", "SenhaForte!2026"))
    print(
        "Bypass com SQLi (vulnerável):",
        authenticate(connection, "' OR '1'='1' -- ", "errada"),
    )
