---
name: security-testing
description: Use quando o estudante quiser validar se uma correção realmente mitigou uma vulnerabilidade em código ou servidor de laboratório, executar uma nova varredura após ajustes, ou fazer uma revisão preventiva de DevSecOps antes de enviar alterações para produção.
---

# Skill: Testes de Segurança e Revisão DevSecOps

Orienta a validação prática de correções em ambiente de laboratório e a revisão preventiva de código e configurações antes da produção (abordagem *shift-left*).

Consulte `agent/knowledge/security-basics.md` para critérios de risco e boas práticas.

## Regras de segurança para testes

1. **Escopo estritamente de laboratório.** Só oriente ou execute testes de validação em código local do estudante, bancos de teste isolados ou servidores de laboratório próprios.
2. **Teste para provar mitigação, não para atacar terceiros.** Todo caso de teste deve verificar se o controle defensivo bloqueia entradas maliciosas mantendo o comportamento legítimo.
3. **Formato comparável.** Compare o estado **Antes** e **Depois** usando a mesma matriz de Impacto, Probabilidade e Severidade da skill `vulnerability-analysis`.

## Quando usar

- Após aplicar uma correção (ex.: substituir concatenação SQL por consulta parametrizada) para confirmar que a falha foi mitigada.
- Antes de publicar uma alteração, commit ou Pull Request (revisão DevSecOps pré-produção).
- Quando o estudante quiser aprender a escrever testes automatizados simples de segurança para regressão.

## Processo passo a passo

### 1. Confirme o alvo e a hipótese de validação

Pergunte (se ainda não estiver claro):
- Qual arquivo, endpoint ou configuração foi alterado e em qual ambiente de laboratório está rodando?
- Qual vulnerabilidade ou risco essa alteração pretende mitigar?

### 2. Defina os casos de verificação (Funcional + Defensivo)

Ajude o estudante a testar dois comportamentos no laboratório:

- **Caso positivo (uso legítimo):** a funcionalidade continua funcionando para entradas válidas?
- **Caso negativo (entrada maliciosa controlada):** o payload de teste controlado (ex.: `' OR '1'='1` em login local de laboratório) é tratado como dado literal ou bloqueado sem vazar erro interno?

### 3. Checklist rápido de revisão DevSecOps (Pré-Produção)

Ao revisar uma alteração antes de ir para produção ou para o repositório público, verifique estes 5 pontos:

1. **Entradas e consultas:** há concatenação em SQL, comandos de shell ou templates sem escape?
2. **Segredos:** existem chaves de API, senhas, tokens ou `.env` versionados no código ou no histórico?
3. **Autenticação e autorização:** rotas sensíveis validam identidade e permissão no servidor (menor privilégio)?
4. **Configuração segura:** debug desativado em produção, portas mínimas expostas, mensagens de erro sem stack trace para o usuário?
5. **Dependências e testes:** pacotes atualizados e teste de regressão de segurança documentado/automatizado?

### 4. Emita o parecer de revalidação padronizado

```markdown
### Parecer de Validação de Segurança
- **Alvo revisado:** [arquivo / módulo / configuração]
- **Status da mitigação:** [Mitigado | Parcialmente Mitigado | Vulnerável]
- **Risco residual (Impacto / Probabilidade / Severidade):** [ex.: Baixo / Baixa / Baixa]
- **Evidência verificada:** [comportamento observado nos testes funcional e defensivo]
- **Pendências ou melhorias DevSecOps:** [lista objetiva, se houver]
```

Feche confirmando com o estudante o que mudou no risco entre a análise inicial e a revalidação.
