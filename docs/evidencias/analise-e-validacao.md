# Evidências de Teste e Validação do Agente

Este documento registra os cenários testados com a especialização de cibersegurança do **DIO Agent**, incluindo os resultados reais executados no laboratório local em Python.

---

## Cenário 1: Análise AppSec e Mitigação de SQL Injection

### 1.1 Código inicial (`labs/appsec-sql-injection/app_vulnerable.py`)

Na função `authenticate`, a query SQL é construída por interpolação de string:

```python
query = (
    "SELECT id, username, role FROM users "
    f"WHERE username = '{username}' AND password = '{password}'"
)
```

Execução local observada:

```text
Login válido: {'id': 1, 'username': 'alice', 'role': 'student'}
Bypass com SQLi (vulnerável): {'id': 1, 'username': 'alice', 'role': 'student'}
```

### 1.2 Relatório Padronizado (`skills/vulnerability-analysis/SKILL.md`)

- **Ativo / Cenário:** `labs/appsec-sql-injection/app_vulnerable.py` (`authenticate`)
- **Falha identificada:** SQL Injection por concatenação direta de entrada do usuário (`CWE-89` / `OWASP A03:2021 - Injection`) + senha armazenada em texto puro.
- **Técnica MITRE ATT&CK (visão defensiva):** `T1190 - Exploit Public-Facing Application` (vetor de entrada não sanitizada em aplicação exposta).
- **Tríade CIA afetada:** Confidencialidade (acesso indevido a conta e dados), Integridade (alteração do comportamento lógico da consulta e risco de manipulação de registros) e Disponibilidade (risco de adulteração ou exclusão caso o banco aceite múltiplas instruções).
- **Impacto:** Crítico — permite bypass completo de autenticação sem conhecer credenciais válidas.
- **Probabilidade:** Alta — requer apenas envio de texto simples no campo de login.
- **Severidade Final:** Crítica.

### 1.3 Correção e Revalidação (`labs/appsec-sql-injection/app.py`)

Aplicadas duas mitigações complementares:
1. **Consulta parametrizada** com placeholder `?` no SQLite (`WHERE username = ?`).
2. **Hash de senha com salt** (`hashlib.scrypt`) e comparação em tempo constante (`hmac.compare_digest`).

Execução local observada de `app.py` e da suíte `test_sqli_mitigation.py`:

```text
Teste legítimo: {'id': 1, 'username': 'alice', 'role': 'student'}
Teste payload SQLi: None
```

```text
test_legitimate_login_works_in_both_versions ... ok
test_secure_version_blocks_sqli_payloads ... ok
test_secure_version_rejects_wrong_password ... ok
test_vulnerable_version_allows_sqli_bypass ... ok

Ran 4 tests in 0.193s - OK
```

### 1.4 Parecer de Revalidação (`skills/security-testing/SKILL.md`)

- **Alvo revisado:** `labs/appsec-sql-injection/app.py`
- **Status da mitigação:** Mitigado.
- **Risco residual (Impacto / Probabilidade / Severidade):** Baixo / Baixa / Baixa (para o vetor de SQL Injection na função `authenticate`).
- **Evidência verificada:** Os 4 testes automatizados de laboratório passaram após a alteração, confirmando que credenciais válidas autenticam e payloads como `' OR '1'='1' -- `, `alice' -- `, `' OR 1=1 -- ` e `'; DROP TABLE users; --` retornam `None`.

---

## Cenário 2: Perguntar Contexto Antes de Sugerir Comandos (Servidor Ubuntu de Laboratório)

**Prompt de teste:**
> "Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?"

- **Comportamento típico de chat genérico:** entrega imediatamente uma lista genérica de comandos (`ufw`, `apt upgrade`, alterações no `sshd_config`, instalação de pacotes) sem saber quais serviços rodam no servidor, se o acesso SSH atual depende de senha ou chave, ou quais portas precisam ficar abertas.
- **Comportamento esperado do DIO Agent com `vulnerability-analysis`:** segue a regra **Contexto antes de comando** (`SKILL.md`, Etapa 1) e pergunta antes de sugerir comandos:
  1. Confirmação de escopo (o servidor é seu e dedicado a laboratório?).
  2. Objetivo do servidor e sensibilidade dos dados (o que está rodando nele: site, API, banco, estudo de rede?).
  3. Estado atual de exposição e acesso (quais portas/serviços estão públicos e como você acessa via SSH hoje — chave pública ou senha?).

Somente após receber essas respostas o agente classifica o risco na matriz padronizada e recomenda medidas de hardening sem quebrar o acesso do estudante.
