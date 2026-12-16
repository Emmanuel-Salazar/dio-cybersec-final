# Laboratório AppSec: SQL Injection e Validação da Mitigação

Este diretório contém um laboratório local em Python (usando apenas biblioteca padrão e SQLite em memória) para reproduzir o fluxo completo ensinado no desafio:

1. **Analisar código vulnerável (`app_vulnerable.py`):** login que concatena a entrada do usuário diretamente na consulta SQL (`CWE-89` / `OWASP A03:2021 - Injection` / `MITRE ATT&CK T1190`).
2. **Corrigir para consulta parametrizada (`app.py`):** substituição da concatenação por placeholders `?` e armazenamento de senha com `hashlib.scrypt` + comparação em tempo constante (`hmac.compare_digest`).
3. **Validar a mitigação (`test_sqli_mitigation.py`):** suíte de testes que comprova o bypass na versão vulnerável e confirma que a versão corrigida bloqueia payloads clássicos de SQL Injection mantendo o login legítimo funcional.

## Como executar localmente

Dentro da pasta `labs/appsec-sql-injection`:

```bash
python test_sqli_mitigation.py
```

Ou a partir da raiz do projeto:

```bash
python -m unittest discover -s labs/appsec-sql-injection -p "test_*.py" -v
```

> ⚠️ **Aviso de uso ético:** `app_vulnerable.py` existe apenas para demonstração educacional em banco SQLite em memória. Nunca utilize concatenação de strings em consultas SQL em sistemas reais.
