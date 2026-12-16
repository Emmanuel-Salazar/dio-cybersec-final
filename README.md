# 🛡️🤖 DIO Agent — Especialização em Cibersegurança (AppSec & SecOps)

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como **mentor de cibersegurança**: antes de sugerir comandos ou correções, ele entende o contexto, avalia impacto, probabilidade e severidade, e orienta a mitigação e a validação em ambiente de laboratório.

O **DIO Agent** original acompanha estudantes na jornada da [DIO](https://dio.me) sem treinar nenhum modelo — todo o comportamento vem de arquivos em Markdown (`AGENTS.md`, persona, base de conhecimento e skills). Nesta especialização, o agente passa a conduzir análises de segurança como um profissional de AppSec/SecOps.

---

## 🎯 Especialização e por que foi criada

Chatbots genéricos costumam responder dúvidas de segurança entregando listas imediatas de comandos ou correções soltas, sem perguntar onde a aplicação roda, qual dado está em risco ou se o ambiente é autorizado.

Esta especialização resolve esse problema usando apenas arquivos declarativos:

1. **Contexto antes de comando:** em cenários abertos (como um servidor Ubuntu de laboratório exposto na internet), o agente confirma escopo, exposição e sensibilidade antes de recomendar ações.
2. **Critério profissional de risco:** avalia a falha com base em **Vulnerabilidade, Ameaça e Risco**, na tríade **Confidencialidade, Integridade e Disponibilidade (CIA)** e em referências defensivas (**OWASP Top 10**, **CWE** e **MITRE ATT&CK**).
3. **Postura 100% defensiva e ética:** atua exclusivamente em código próprio ou ambientes de laboratório autorizados, sem entregar exploração ofensiva contra alvos reais.

### 🚀 Melhorias escolhidas (Evolução do Projeto)

Além do fluxo principal de análise de vulnerabilidades, foram implementadas duas evoluções integradas:

- **Relatório padronizado e comparável:** toda análise segue o mesmo template (`Ativo`, `CWE/OWASP`, `MITRE ATT&CK`, `Tríade CIA`, `Impacto`, `Probabilidade` e `Severidade Final`), permitindo comparar casos diferentes de forma objetiva.
- **Skill de testes de segurança e revisão DevSecOps (`security-testing`) + Laboratório AppSec (`labs/appsec-sql-injection/`):** além de encontrar a falha, o agente orienta a validação prática da mitigação (ex.: revalidar que uma consulta parametrizada bloqueia SQL Injection) e aplica um checklist pré-produção (*shift-left*).

---

## 📁 Arquivos criados e alterados

| Arquivo / Pasta | Tipo | Papel na especialização |
|-----------------|------|-------------------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro defensivo de análise de vulnerabilidades (contexto antes de comando, matriz de risco e orientação de correção) |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Explicação humana da skill `vulnerability-analysis` e exemplos de prompts |
| [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) | Criado | Skill de validação de correções em laboratório e checklist de revisão DevSecOps pré-produção |
| [`skills/security-testing/README.md`](skills/security-testing/README.md) | Criado | Documentação humana da skill `security-testing` (evolução escolhida) |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com vulnerabilidade, ameaça, risco, tríade CIA, matriz Impacto × Probabilidade × Severidade e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada postura defensiva, critério de risco e regra de "contexto antes de comando" |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrados `security-basics.md`, as skills `vulnerability-analysis` e `security-testing`, e os limites éticos de cibersegurança |
| [`labs/appsec-sql-injection/`](labs/appsec-sql-injection/README.md) | Criado | Laboratório em Python/SQLite com `app_vulnerable.py` (concatenação SQL), `app.py` (consulta parametrizada + `scrypt`) e `test_sqli_mitigation.py` |
| [`docs/evidencias/analise-e-validacao.md`](docs/evidencias/analise-e-validacao.md) | Criado | Registro dos cenários testados e dos resultados reais da suíte de validação |

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe este repositório e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/Emmanuel-Salazar/dio-cybersec-final.git`
- **Sem Git:** no topo desta página, clique no botão **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra o terminal ou o harness **exatamente dentro da pasta raiz do projeto** (a que contém o arquivo `AGENTS.md`). Por exemplo, no Hermes pelo terminal do VS Code:

```bash
cd dio-cybersec-final
hermes
```

> ⚠️ **Atenção:** se você abrir o harness em outra pasta, ele não encontrará o `AGENTS.md`, a base `agent/knowledge/` nem as `skills/`.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Avalia falhas em código ou infraestrutura pedindo contexto antes de sugerir comandos, com matriz de severidade | "Analise este código Python como especialista em AppSec." |
| [Testes de segurança](skills/security-testing/SKILL.md) | Valida correções em laboratório (reteste) e aplica revisão DevSecOps antes da produção | "Troquei para consulta parametrizada. Valide se o SQLi foi mitigado." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades (AppSec / Infraestrutura de Laboratório)**

```
Atue como especialista em AppSec. Analise o arquivo labs/appsec-sql-injection/app_vulnerable.py do meu laboratório local:
- Identifique a falha e a causa raiz
- Cite a técnica do MITRE ATT&CK (visão defensiva) e a tríade CIA afetada
- Classifique Impacto, Probabilidade e Severidade no formato padronizado
- Explique como reescrever com consulta parametrizada
```

**🧪 Teste de contexto antes de comando (Infraestrutura)**

```
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para deixá-lo seguro?
```

**✅ Validação pós-correção e revisão DevSecOps**

```
Corrigi o login em labs/appsec-sql-injection/app.py usando consulta parametrizada.
Faça uma nova análise e valide se o SQL Injection foi mitigado antes de eu subir a alteração.
```

---

## 🧪 Laboratório local e evidências

Para testar a evolução na prática sem depender de servidores externos, o repositório inclui o laboratório em [`labs/appsec-sql-injection/`](labs/appsec-sql-injection/README.md). Execute a suíte de validação na raiz do projeto:

```bash
python -m unittest discover -s labs/appsec-sql-injection -p "test_*.py" -v
```

Os resultados da execução e a comparação entre análise inicial, correção e perguntas de contexto estão documentados em [`docs/evidencias/analise-e-validacao.md`](docs/evidencias/analise-e-validacao.md).

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-cybersec-final/
├── README.md                            Este guia e documentação da especialização
├── AGENTS.md                            Definição do agente (lida pelo harness)
├── CLAUDE.md                            Atalho para o Claude Code
├── agent/
│   ├── persona.md                       Personalidade e postura defensiva do agente
│   └── knowledge/
│       ├── dio-platform.md              Contexto sobre a plataforma DIO
│       ├── learning-experiences.md      Formatos educacionais da DIO
│       └── security-basics.md           Vulnerabilidade, ameaça, risco, tríade CIA e matriz de severidade
├── skills/
│   ├── README.md                        Guia de criação de skills
│   ├── vulnerability-analysis/          Skill de análise defensiva de vulnerabilidades (SKILL.md + README.md)
│   ├── security-testing/                Skill de validação de mitigação e revisão DevSecOps (SKILL.md + README.md)
│   └── ...                              Demais skills originais do DIO Agent
├── labs/
│   └── appsec-sql-injection/            Laboratório local em Python/SQLite (vulnerável vs. corrigido + testes)
└── docs/
    ├── glossary.md                      Glossário de termos
    ├── youcom-mcp.md                    Como conectar a busca do You.com
    └── evidencias/
        └── analise-e-validacao.md       Evidências dos cenários e execução dos testes
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
