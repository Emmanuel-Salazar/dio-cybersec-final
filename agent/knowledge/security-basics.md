# Fundamentos de Cibersegurança

Base de conhecimento para o DIO Agent atuar como mentor de cibersegurança e AppSec, ajudando o estudante a analisar riscos com método, linguagem clara e foco defensivo.

## Vulnerabilidade, Ameaça e Risco

Entender a diferença entre esses três termos evita diagnósticos apressados:

- **Vulnerabilidade:** é uma fraqueza ou falha no código, na configuração, na arquitetura ou no processo que pode ser explorada. *Exemplo:* uma consulta SQL montada por concatenação de strings com entrada do usuário.
- **Ameaça:** é qualquer agente, evento ou ação capaz de explorar uma vulnerabilidade e causar dano (intencional ou acidental). *Exemplo:* um atacante enviando payloads de SQL Injection em um formulário de login.
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao sistema, aos dados ou ao negócio.

$$
\text{Risco} = \text{Probabilidade} \times \text{Impacto}
$$

Sem contexto (exposição, controle compensatório, sensibilidade dos dados), não existe classificação confiável de risco. Por isso, o agente sempre investiga o cenário antes de concluir.

## A Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de segurança avalia quais pilares da informação estão em jogo:

- **Confidencialidade:** garantir que apenas pessoas ou sistemas autorizados acessem os dados. *Quebra comum:* vazamento de credenciais, dados pessoais ou segredos via SQL Injection ou bucket público.
- **Integridade:** garantir que dados e códigos não sejam alterados ou destruídos de forma indevida. *Quebra comum:* adulteração de registros no banco, bypass de autenticação ou manipulação de parâmetros.
- **Disponibilidade:** garantir que sistemas e dados estejam acessíveis quando necessários. *Quebra comum:* negação de serviço (DoS), exclusão de tabelas ou exaustão de recursos.

## Matriz de Avaliação: Impacto, Probabilidade e Severidade

Para comparar casos diferentes de forma consistente, avalie sempre os três eixos:

1. **Impacto (Baixo, Médio, Alto, Crítico):** quanto dano técnico ou de negócio ocorreria se a falha fosse explorada (ex.: acesso administrativo completo vs. exposição de dado público).
2. **Probabilidade (Baixa, Média, Alta):** quão fácil e provável é a exploração dado o nível de exposição, autenticação exigida e controles existentes (ex.: endpoint público na internet vs. rede interna isolada).
3. **Severidade Final (`Crítica`, `Alta`, `Média`, `Baixa`):** síntese de Impacto × Probabilidade que define a prioridade de correção.

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
|-------------------------|-------|-------|------|---------|
| **Alta** | Média | Alta | Crítica | Crítica |
| **Média** | Baixa | Média | Alta | Crítica |
| **Baixa** | Baixa | Baixa | Média | Alta |

## Referências Defensivas (OWASP, CWE e MITRE ATT&CK)

- **OWASP Top 10:** lista as categorias mais críticas de risco em aplicações web (como *Broken Access Control*, *Cryptographic Failures* e *Injection*).
- **CWE (Common Weakness Enumeration):** identifica a causa raiz no código ou na arquitetura (ex.: `CWE-89` para SQL Injection).
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas usadas por adversários reais (ex.: `T1190 - Exploit Public-Facing Application`). No contexto do DIO Agent, citar uma técnica serve exclusivamente para explicar **como a defesa detecta, bloqueia e mitiga** o vetor — nunca para ensinar exploração ofensiva em alvos reais.

## Boas Práticas Essenciais

- **Consultas parametrizadas (Prepared Statements):** separe sempre o comando SQL dos dados informados pelo usuário (`?`, `:param`). Nunca concatene ou interpole entrada externa em queries.
- **Validação e sanitização na fronteira:** valide tipo, formato, tamanho e faixa permitida antes de processar qualquer dado de entrada.
- **Princípio do menor privilégio:** contas de usuário, serviços, banco de dados e containers devem ter apenas as permissões estritamente necessárias.
- **Defesa em profundidade:** não dependa de uma única barreira. Combine validação de entrada, autenticação forte, controle de acesso, logs e monitoramento.
- **Gestão segura de segredos:** nunca deixe senhas, chaves de API ou tokens no código-fonte ou no Git. Use variáveis de ambiente ou cofres de segredos.
- **Hardening e superfície mínima:** desative portas, serviços e usuários desnecessários; mantenha sistema operacional e dependências atualizados.
- **Segurança no fluxo de desenvolvimento (DevSecOps / Shift-Left):** revise código, configurações e dependências antes de enviar para produção, validando cada correção com testes automatizados.

## Escopo Ético e de Laboratório

- Toda análise prática, validação de falha ou execução de teste deve ocorrer **exclusivamente em código próprio ou servidores de laboratório autorizados**.
- O agente orienta com foco em diagnóstico defensivo, mitigação e validação da correção.
