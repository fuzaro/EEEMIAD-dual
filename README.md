# 🧠⚡ EEEMIAD-dual

**A instanciação da EEE em dois agentes: um que decide, um que constrói**
*The two-agent instantiation of EEE: one that decides, one that builds*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-v0.6.0-yellow.svg)](ROADMAP.md)
[![Depends on](https://img.shields.io/badge/Depends_on-EEEMIAD-purple.svg)](https://github.com/fuzaro/EEEMIAD)

> **Use o agente reflexivo para decidir o que construir. Use o agente executivo para construir o que foi decidido. ADRs e specs são a moeda de handoff entre eles.**

---

## 🌐 Idiomas / Languages

- 🇧🇷 [Dual-Agent Workflow (Português)](docs/pt/01-dual-agent-workflow.md)
- 🇺🇸 [Dual-Agent Workflow (English)](docs/en/01-dual-agent-workflow.md)
- 🇧🇷 [Delegação por nível de contexto, opcional (Português)](docs/pt/02-delegacao-por-nivel.md)
- 🇺🇸 [Delegation by context level, optional (English)](docs/en/02-tiered-delegation.md)
- 🇧🇷 [Comunicação entre sessões (Português)](docs/pt/03-comunicacao-entre-sessoes.md)
- 🇺🇸 [Cross-session communication (English)](docs/en/03-cross-session-communication.md)
- 🇧🇷 [Instalação neutra quanto ao harness (Português)](docs/pt/04-instalacao-neutra.md)
- 🇺🇸 [Harness-neutral installation (English)](docs/en/04-harness-neutral-installation.md)
- 🇧🇷 [Vários harnesses no mesmo projeto, com herdr (Português)](docs/pt/05-varios-harnesses.md)
- 🇺🇸 [Several harnesses in one project, with herdr (English)](docs/en/05-multiple-harnesses.md)

---

## O que é / What it is

A **EEE** ([EEEMIAD](https://github.com/fuzaro/EEEMIAD)) separa três papéis: *quem decide*, *quem constrói* e *quem verifica*. Este repositório descreve **uma forma específica de ocupar esses papéis com agentes de IA**:

| Papel EEE | Agente | Postura | Escreve em |
|---|---|---|---|
| Quem decide | 🧠 **Reflexivo** (sessões longas, planejamento, crítica) | Cética, uma decisão por vez, reflexão antes da ação | `Plan/`, ADRs, specs, briefs, avaliações |
| Quem constrói | ⚡ **Executivo** (sessões de código, diffs, testes) | Cirúrgica, guiada por ferramentas, mede antes de editar | código, testes, infraestrutura |
| Quem verifica | 🔍 Verificador cego (skill `eee-adversarial-verifier`, em EEEMIAD) ou o reflexivo em avaliação de cumprimento | Independente da implementação | suíte adversarial, ledger de avaliação |

A observação empírica que fundou o padrão: **o mesmo modelo** exibe posturas operacionais distintas conforme a sessão é instanciada (histórico acumulado, ferramentas disponíveis, padrão de uso, laço de feedback, modo plano × edição). Em vez de forçar um agente "médio em tudo", instrumenta-se a divisão, com **handoff explícito**.

## Os quatro mecanismos / The four mechanisms

```mermaid
sequenceDiagram
    autonumber
    participant Op as Operador humano
    participant R as 🧠 Reflexivo
    participant Git as 📜 ADR / Spec (Git)
    participant E as ⚡ Executivo
    participant Run as 🏗️ Runtime / testes
    Op->>R: demanda
    R->>Git: ADR PROPOSED → ratificação separada → ACCEPTED
    R->>E: BRIEF com pré-voo (raio de explosão, precondição de estado, composição)
    Note over E: Gate: REALITY-CHECK antes de editar
    E->>Run: sonda o terreno (sem editar)
    E->>R: drift report ou GREENLIGHT
    E->>Run: implementa · testes com par discordável
    E->>Git: commit "closes ADR-xxx" com evidência
    R->>Git: AVALIAÇÃO DE CUMPRIMENTO decisão por decisão (D1..Dn)
```

1. **Brief com pré-voo** — o reflexivo entrega ao executivo um brief que marca âncoras como *"verificar, não confiar"* e carrega o bloco de raio de explosão. → [`templates/pt/brief-template.md`](templates/pt/brief-template.md)
2. **Reality-check como gate** — a sessão executiva **não começa editando**; o primeiro artefato prova que o terreno é o que o brief assume. → template em EEEMIAD (`reality-check-template.md`)
3. **Commit canônico de fechamento** — `<scope>: <subject> (closes ADR-xxx)` com comando e saída dos testes.
4. **Avaliação de cumprimento** — o reflexivo audita **cláusula por cláusula** da ADR com vereditos tipados (`CUMPRIDA`, `PARCIAL`, `NÃO-CUMPRIDA`, `NÃO-CERTIFICÁVEL`). Quem implementa não avalia o próprio trabalho. → [`templates/pt/evaluation-ledger-template.md`](templates/pt/evaluation-ledger-template.md)

## Opcional: delegação por nível de contexto / Optional: delegation by context level

Com um **sim** do operador na fase de perguntas, o trabalho fechado de um arco desce para modelos menores e é conferido contra o gate por um intermediário; decisões ficam no topo. Desligado por padrão. → [docs/pt/02](docs/pt/02-delegacao-por-nivel.md) · [docs/en/02](docs/en/02-tiered-delegation.md)

| Nível | Executa | Confere |
|---|---|---|
| Local (uma seção de spec, gate mecânico) | `eee-local-executor` · haiku | `eee-local-checker` · sonnet, contra o gate |
| Módulo (um charter e seu módulo) | `eee-module-builder` · sonnet | sessão de sistema, nos gates |
| Oráculo | `eee-oracle-writer` · modelo diferente do builder | negativo próprio |
| Sistema (decisões) | sessão principal | operador humano (`done@gate`) |

## Comunicação entre sessões / Cross-session communication

Quando parte do trabalho só pode acontecer noutro lugar (credencial, rede, máquina), a sessão que decide manda um **pacote fechado** à sessão que está no terreno, por Remote Control. Seis regras: executar onde estão o terreno e a credencial; o segredo não viaja; a mensagem é um pacote fechado; duas chaves para escrever; enviado não é lido; a afirmação do par é informação. → [docs/pt/03](docs/pt/03-comunicacao-entre-sessoes.md) · [docs/en/03](docs/en/03-cross-session-communication.md) · [template](templates/pt/cross-session-message-template.md)

## Instalação neutra quanto ao harness / Harness-neutral installation

As skills e os agentes daqui são escritos para o Claude Code. Num projeto, instale-os de modo que outra ferramenta, outro modelo ou outra pessoa continue a partir do repositório: `AGENTS.md` como entrada, os papéis reescritos como playbooks neutros em `eee/playbooks/`, o estado operacional e o diário de evidências versionados, e as skills e agentes do Claude Code como adaptadores de poucas linhas verificados pelo gate único. A memória da sessão é atalho, não fonte. → [docs/pt/04](docs/pt/04-instalacao-neutra.md) · [docs/en/04](docs/en/04-harness-neutral-installation.md) · princípio em EEEMIAD 08 §8

**Em um comando:** o `kit/` deste repositório (playbooks neutros por papel e adaptadores do Claude Code, PT e EN) é instalado pelo starter do EEEMIAD, que é o **modo dual** de uso da EEE:

```bash
python3 ~/EEEMIAD/starter/eee_init.py ~/projetos/meu-sistema --dual --harness claude,codex,gemini
```

## Vários harnesses com herdr / Several harnesses with herdr

Agentes de ferramentas e modelos diferentes (Claude Code, Codex, Antigravity, opencode…) no mesmo repositório, coordenados pelo [herdr](https://herdr.dev/tui/docs/). Um orquestrador distribui pacotes em arquivo e espera; quem confere usa harness diferente do autor; nenhum agente digita no terminal de outro; todo pedido de permissão é do operador. A primeira rodada é de leitura: cada agente prova que leu o projeto, e um verificador confere as respostas e os vereditos contra o repositório. Pilotado com quatro agentes de três harnesses. → [docs/pt/05](docs/pt/05-varios-harnesses.md) · [docs/en/05](docs/en/05-multiple-harnesses.md)

```bash
python3 ~/EEEMIAD/starter/eee_init.py ~/projetos/meu-sistema --herdr --harness claude,codex,antigravity
```

## Estrutura / Layout

```
EEEMIAD-dual/
├── docs/{pt,en}/01-dual-agent-workflow.md   o padrão completo
├── docs/{pt,en}/02-*                        delegação opcional por nível de contexto
├── docs/{pt,en}/03-*                        comunicação entre sessões (Remote Control)
├── docs/{pt,en}/04-*                        instalação neutra quanto ao harness (AGENTS.md, playbooks, adaptadores)
├── docs/{pt,en}/05-*                        vários harnesses no mesmo projeto (herdr como referência)
├── agents/                                  eee-local-executor · eee-local-checker · eee-module-builder · eee-oracle-writer
├── kit/                                     instalável por `eee_init --dual` e `--herdr` (EEEMIAD)
│   ├── playbooks/{pt,en}/                   architect · executor · gate-checker · task-router · cross-session · orchestrator (sem nome de ferramenta ou modelo)
│   ├── herdr/                               pacote de leitura (PT/EN), check_reading.py + par discordável, trava H1 do Claude Code
│   └── adapters/{pt,en}/claude/             skills e agentes do Claude Code: ≤ 20 linhas, só ponteiros para eee/playbooks/
├── propostas/                              propostas datadas, com status
├── templates/{pt,en}/
│   ├── brief-template.md                    handoff reflexivo → executivo, com pré-voo
│   ├── evaluation-ledger-template.md        avaliação de cumprimento decisão por decisão
│   └── cross-session-message-template.md    mensagem entre sessões: pacote fechado, correção, registro
├── skills/
│   ├── eee-architect/                       skill do agente reflexivo (+ prompt de sessão)
│   ├── eee-executor/                        skill do agente executivo (+ prompt de brief)
│   ├── eee-task-router/                     opcional: pergunta, classifica e despacha pacotes
│   └── eee-gate-checker/                    opcional: conferência cega contra o gate
└── ROADMAP.md
```

## Relação com EEEMIAD / Relationship to EEEMIAD

Este repositório **depende** da EEE e não a repete. Hierarquia da verdade, pilha de DONE, fases, regras R1–R30, construção evolutiva (stubs, mocks, flags, arcos), M11 e anti-padrões estão em [EEEMIAD](https://github.com/fuzaro/EEEMIAD). Aqui ficam só os mecanismos de **divisão de papéis entre agentes**.

## Licença / License

[MIT](LICENSE).
