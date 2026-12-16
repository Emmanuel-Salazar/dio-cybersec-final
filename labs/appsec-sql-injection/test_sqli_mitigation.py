"""
Testes automatizados de laboratório para comprovar a vulnerabilidade inicial
(app_vulnerable.py) e a mitigação com consulta parametrizada (app.py).
"""

from __future__ import annotations

import sqlite3
import unittest

import app as secure_app
import app_vulnerable


class SqlInjectionMitigationTest(unittest.TestCase):
    """Compara o comportamento de autenticação antes e depois da correção."""

    def setUp(self) -> None:
        self.vuln_conn = sqlite3.connect(":memory:")
        app_vulnerable.init_db(self.vuln_conn)

        self.secure_conn = sqlite3.connect(":memory:")
        secure_app.init_db(self.secure_conn)

    def tearDown(self) -> None:
        self.vuln_conn.close()
        self.secure_conn.close()

    def test_legitimate_login_works_in_both_versions(self) -> None:
        vuln_user = app_vulnerable.authenticate(
            self.vuln_conn, "alice", "SenhaForte!2026"
        )
        secure_user = secure_app.authenticate(
            self.secure_conn, "alice", "SenhaForte!2026"
        )
        self.assertIsNotNone(vuln_user)
        self.assertIsNotNone(secure_user)
        self.assertEqual(secure_user["username"], "alice")

    def test_vulnerable_version_allows_sqli_bypass(self) -> None:
        bypassed = app_vulnerable.authenticate(
            self.vuln_conn, "' OR '1'='1' -- ", "senha_invalida"
        )
        self.assertIsNotNone(
            bypassed,
            "A versão vulnerável de laboratório deve demonstrar o bypass.",
        )

    def test_secure_version_blocks_sqli_payloads(self) -> None:
        payloads = [
            "' OR '1'='1' -- ",
            "alice' -- ",
            "' OR 1=1 -- ",
            "'; DROP TABLE users; --",
        ]
        for payload in payloads:
            with self.subTest(payload=payload):
                result = secure_app.authenticate(
                    self.secure_conn, payload, "senha_invalida"
                )
                self.assertIsNone(result)

    def test_secure_version_rejects_wrong_password(self) -> None:
        result = secure_app.authenticate(
            self.secure_conn, "alice", "SenhaErrada"
        )
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
