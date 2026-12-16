# Skill: Testes de Segurança e Revisão DevSecOps (`security-testing`)

Esta skill representa a **evolução escolhida** para o projeto, conectando a análise de vulnerabilidades à prática de **validação de correções** e **revisão preventiva no fluxo de desenvolvimento (DevSecOps)**.

## O que ela resolve

Descobrir uma falha é apenas metade do trabalho. Na prática profissional, é preciso:

1. **Provar que a correção funcionou:** rodar uma nova análise e testes controlados no laboratório para confirmar a mitigação (por exemplo, validar que a troca de concatenação SQL por consulta parametrizada bloqueia o bypass de login).
2. **Prevenir regressões antes da produção:** aplicar um checklist objetivo de DevSecOps (*shift-left*) em cada alteração antes do deploy ou do push.
3. **Comparar risco antes e depois:** manter o mesmo formato de severidade para medir a redução de risco.

## Estrutura dos arquivos

- [`SKILL.md`](SKILL.md): guia passo a passo de validação e revisão pré-produção seguido pelo agente.
- [`../../labs/appsec-sql-injection/README.md`](../../labs/appsec-sql-injection/README.md): laboratório prático em Python + SQLite para testar essa skill na prática.

## Como usar (exemplos de prompt)

**1. Revalidar uma correção:**
> "Troquei o login do `app.py` para usar consulta parametrizada. Faça uma nova varredura e me ajude a validar no laboratório que o SQL Injection foi mitigado."

**2. Revisão DevSecOps pré-produção:**
> "Antes de subir essa alteração para produção, faça uma revisão DevSecOps deste código e das configurações para checar segredos, entradas e permissões."
