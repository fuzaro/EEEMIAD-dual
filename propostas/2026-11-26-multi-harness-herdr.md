# 📐 PROPOSTA · EEEMIAD-dual como modo de uso da EEE, com vários harnesses e herdr como facilitador

```yaml
status: ACEITA               # 2026-11-26: piloto de leitura feito (3/3 respostas, 3 vereditos de harness ≠ autor, trava H1 negada dentro da pasta e refutada fora); operador: "quero a EEEMIAD com a opção de dual com herdr" (v0.6.0, EEEMIAD 2.0.0). Antes: 2026-11-26: operador aprovou a parte 1 ("aprove a parte 1 e implemente"); parte 2 em piloto: "herdr instalado. Podemos começar testando todas instancias do mesmo harness, Claude code e Antigravity, codex. misturando entre eles."
data: 2026-11-26
afeta: EEEMIAD (README, ch. 01, ch. 08, ch. 12, starter) · EEEMIAD-dual (doc 05 novo, playbooks, templates, ROADMAP)
nivel_de_prova: 2           # herdr lido da documentação publicada; nada exercitado nesta máquina (herdr ausente)
fontes:
  - https://herdr.dev/tui/docs/ (index, install, concepts, agents, agent-automation, cli-reference, integrations, configuration, session-state, socket-api, plugins, connecting-machines, marketplace)
  - https://github.com/herdrdev/herdr-app/blob/master/defaults/AGENTS.md e docs/security.md
```

---

## 0. Resumo

1. **Modo de uso.** Hoje o EEEMIAD cita o EEEMIAD-dual só como "repositório irmão". A proposta é apresentá-lo como o **segundo modo de uso** da EEE: um agente com um humano (modo base, só EEEMIAD) ou **vários agentes em papéis separados**, em harnesses e modelos diferentes, colaborando e se contestando (modo dual, EEEMIAD + EEEMIAD-dual). O `eee_init` ganha `--dual` para instalar os playbooks e adaptadores.
2. **herdr.** O herdr serve como **facilitador de transporte**: põe Claude Code, Codex, OpenCode, Copilot CLI, Gemini CLI e outros lado a lado, cada um numa *worktree* git própria. Permite a um agente iniciar outro, enviar um prompt, esperar o estado `done` e ler a saída por CLI. É o que faltava para o modo dual sair de "duas sessões do mesmo harness" para **harnesses diferentes**. Isso fecha a pendência v0.4.0 do ROADMAP e o P30 do arquivo-geral.
3. **O herdr não entra na metodologia.** Ele não sabe o que é brief, gate ou `done@gate`. Entra como **adaptador opcional**, com regras que ele não garante sozinho. A principal: o herdr deixa um agente digitar no diálogo de aprovação de outro, e a EEE proíbe isso (seção 3).
4. **Recomendação:** aprovar a parte 1 já. A parte 2 é aprovada como **arco piloto** (seção 7), da P1 à P4, num trabalho real do arquivo-geral, antes de virar documento normativo.

---

## 1. Por que vários harnesses

A EEE já exige independência entre quem faz e quem confere. Pela R2, o par discordável é escrito por quem não leu a implementação. No dual 02, oráculo e builder nunca usam o mesmo modelo. O dual 01 separa o papel reflexivo do executivo. O limite é prático: hoje essa independência é **entre sessões do mesmo harness**, com modelos da mesma família. A literatura citada no EEEMIAD (ch. 09, limites da autocorreção) e a medição interna (~0,51 → ~0,62 como limite superior) apontam para o mesmo risco: **erros correlacionados passam pela própria verificação**.

Pôr um agente de outro fornecedor como oráculo ou conferente reduz essa correlação. **Isso é hipótese, não resultado.** A proposta inclui medir (seção 7, P3).

---

## 2. Avaliação do herdr contra o que o modo dual precisa

Todas as linhas abaixo têm nível 2 (lido da documentação). Nenhuma foi exercitada.

| Necessidade do modo dual | Recurso do herdr | Aderência | Ressalva |
|---|---|---|---|
| Papéis em **harnesses e modelos diferentes** | Mais de 18 CLIs com integração (Claude Code, Codex, Copilot CLI, Cursor, OpenCode…), outros com detecção de estado (Gemini CLI, Amp, Cline); `herdr agent start <nome> --kind <cli>` | **alta** | Gemini e Cline são "menos testados"; não encontrei menção ao Aider |
| **Isolamento** de escrita por papel | `herdr worktree create --branch B --base REF`: uma checkout por papel | **alta** para branch e arquivos | Não isola **permissões**: cada harness continua com o próprio modo de permissão, configurado por papel |
| Oráculo que **não lê a implementação** | worktree criada a partir do commit da spec (`--base <commit-da-spec>`) | **alta, e mecânica** | O oráculo ainda pode rodar `git log`/`git show`; a regra continua no playbook, mas a checkout já não contém o código |
| Handoff por **pacote fechado** (brief, reality-check, pacote, relatório) | `herdr agent prompt <alvo> "<texto>" --wait`; o próprio guia sugere "escreva a resposta num arquivo e devolva só o caminho" | **média** | O transporte é texto num terminal. A EEE exige o artefato **no repositório**: a mensagem leva só o caminho e uma linha |
| Conferente que **não vê o raciocínio** do executor | panes e processos separados, contextos separados | **alta** | Quem orquestra precisa não repassar a tela do executor (`agent read`) ao conferente |
| Laço de orquestração **sem o humano** fazer polling | `herdr agent wait <alvo> --until done`, estados `working/blocked/done/idle/unknown`, `events.subscribe` | **média** | A detecção é heurística de tela. A doc avisa: idle errado faz a automação digitar num diálogo de aprovação |
| **Duas chaves** para escrita (dual 03 §4) | `agent prompt` recusa um alvo `blocked` (`agent_blocked`) | **parcial** | `pane send-keys`, `send-text` e `run` **não recusam**: um agente pode aprovar o pedido de permissão de outro |
| Sessão **noutra máquina** com credencial (dual 03) | `herdr machine add` por SSH; cada máquina com servidor próprio | **média** | Tudo o que a sessão remota imprimir fica legível por `agent read`, inclusive um segredo impresso por engano |
| **Neutralidade** de harness (dual 04) | cada CLI lê o próprio arquivo de instruções; o herdr não impõe formato | **alta** | O `AGENTS.md` canônico continua sendo a entrada; o herdr não o lê |
| **Medição** (ROADMAP v0.6.0) | stream de eventos do socket (`events.subscribe`), em JSON por linha | **média** | Serve para tempo por etapa e número de rodadas. Não é evidência de correção |
| Diário e estado | — | n/a | Ficam no repositório (`eee/log.md`, `eee/state/`). O herdr não é fonte |

**Maturidade e superfície.**
- **Versão:** TUI 0.9.x, pré-1.0, Apache-2.0, binário único em Rust, Linux, macOS e Windows. Muito adotado (cerca de 53 mil estrelas).
- **Hooks:** `herdr integration install <cli>` edita a configuração de cada harness, como os hooks em `~/.claude/settings.json` e `~/.codex/hooks.json`. É preciso revisar o que ele grava antes de aceitar.
- **Atualizações e plugins:** os manifestos de detecção vêm de herdr.dev (dá para desligar com `[update] manifest_check = false`). O marketplace de plugins é indexado automaticamente e não é revisado.
- **App desktop** (a versão "nutella"): telemetria ligada por padrão e mods tratados como código confiável, sem sandbox. Na TUI, não encontrei menção a telemetria (não verificado).

---

## 3. Regras obrigatórias: o que o herdr permite e a EEE proíbe

| # | Regra | Por quê | Como verificar |
|---|---|---|---|
| H1 | **Nenhum agente responde ao `blocked` de outro.** Pedido de permissão, pergunta ou aprovação é do humano. Agentes usam só `agent prompt`, que recusa `blocked`, `agent read`, `agent wait`, `pane read` e `pane wait-output`. **Proibidos para agentes:** `pane send-keys`, `pane send-text`, `pane run` e `agent send-keys`. | É a lavagem de permissão do dual 03 §4, agora com ferramenta: um agente aprovando o pedido de outro equivale a uma sessão fazer pela outra o que foi negado | Hook de pré-execução em cada harness que nega esses subcomandos; probe-and-revert: um agente tenta `send-keys` num pane bloqueado e precisa ser barrado |
| H2 | **O handoff vive no repositório.** A mensagem do herdr leva uma linha e um caminho (`eee/handoff/<arco>/NN-<tipo>.md`). Conteúdo só na tela não existe para a EEE | R15: tela lida por `agent read` é detecção, não evidência; diário e charter citam arquivos e comandos | O gate verifica que cada entrada de handoff citada no charter existe |
| H3 | **Estado do herdr é conveniência, não gate.** `done` e `idle` dizem "pode olhar". Quem fecha é o gate (`tools/gate.sh`) rodado de novo por quem confere. `unknown` vale como "esperar o humano" | M11: decisão falha fechada; a heurística de tela pode errar | Probe: um relatório dizendo "pronto" com o gate vermelho não pode avançar |
| H4 | **Um papel, uma worktree, um modo de permissão.** O reflexivo não tem worktree de código. O oráculo nasce do commit da spec. O conferente não tem permissão de edição | Dual 01 §2 (permissão de escrita) e dual 02 §3 (conferente sem editar) | `herdr worktree list` mais o modo de permissão declarado no charter (`roles:`) |
| H5 | **Segredo não aparece em tela.** Histórico de pane desligado (`[experimental] pane_history` fica `false`, que é o padrão). A sessão com credencial nunca imprime valor | O histórico é gravado em texto puro; `agent read` expõe a tela a outros agentes | Linha de pré-voo no template de mensagem entre sessões |
| H6 | **Superfície mínima.** Sem plugins do marketplace, sem app desktop por enquanto, `manifest_check` decidido pelo operador, instalação por pacote (brew, mise ou binário de release com checksum) em vez de `curl \| sh`, e revisão do diff que `integration install` grava em cada harness | É cadeia de suprimentos num ponto que controla todos os agentes | Registro em `eee/state/environments/` com versão do herdr e integrações instaladas |

---

## 4. Topologia proposta (colaborativa e adversarial)

```mermaid
flowchart LR
    H["👤 Operador<br/>responde a todo blocked<br/>done@gate"]
    subgraph herdr["herdr · workspace do projeto"]
        R["🧠 Reflexivo<br/>harness A · modelo maior<br/>sem worktree de código<br/>Plan, ADR, brief"]
        E["⚡ Executivo<br/>harness B · worktree arc/ARC-x<br/>implementa"]
        O["🎯 Oráculo<br/>harness C · fornecedor ≠ B<br/>worktree oracle/ARC-x<br/>base = commit da spec"]
        C["🔍 Conferente<br/>harness ≠ E · sem edição<br/>roda o gate"]
    end
    Repo[("📜 repositório<br/>eee/handoff/ · charter · log")]
    R -- "prompt: caminho do brief" --> E
    R -- "prompt: caminho da spec" --> O
    E -- "reality-check, relatório (arquivo)" --> Repo
    O -- "testes adversariais (arquivo)" --> Repo
    Repo -- "pacote + relatório, sem o raciocínio de E" --> C
    C -- "APPROVED / RETURNED / ESCALATE (arquivo)" --> Repo
    R -. "agent wait --until done" .-> E
    H -. "atende blocked" .-> E
    H -. "atende blocked" .-> O
```

Um exemplo possível com o que já está instalado aqui: **Claude Code** como reflexivo, **OpenCode** ou **Copilot CLI** como executivo e outro deles, de **fornecedor diferente do executivo**, como oráculo e conferente. Os modelos são escolha do operador e vão no charter (`roles:`).

---

## 5. TUI ou app

| | TUI (`herdr`) | App (`herdr-app` + `hc`) |
|---|---|---|
| Automação por CLI e socket | completa, documentada | sim, por `herdr-app do` e `hc` |
| Servidor sem cabeça, por SSH | sim | precisa de sessão gráfica |
| Requisitos nesta máquina | binário único | **Vulkan e desktop: Vulkan não detectado aqui** |
| Telemetria | não mencionada (não verificado) | ligada por padrão |
| Extensões | plugins (rodam como o usuário) | mods JavaScript sem sandbox |

**Recomendação: TUI.** O app fica fora da proposta até alguém precisar dele.

---

## 6. Mudanças concretas

**EEEMIAD (parte 1, sem dependência do herdr)**
- README e ch. 01 ganham uma tabela "Modos de uso": **base** (um agente com humano, só EEEMIAD) e **dual** (papéis separados em agentes, harnesses e modelos diferentes, com EEEMIAD-dual). Cada linha diz quando usar e o custo.
- Ch. 08 §5 e §6: o ponteiro para o EEEMIAD-dual vira "modo dual", com critério de adoção: arco com decisão de arquitetura, oráculo independente desejado ou credencial em outro lugar.
- Ch. 12 (Primeiros passos): seção curta "Quero usar mais de um agente", apontando para o dual.
- `starter/eee_init.py --dual <pasta-do-EEEMIAD-dual>`: copia os playbooks neutros para `eee/playbooks/`, os templates do dual para `eee/kit/`, os adaptadores do Claude Code para `.claude/` e grava a origem no `eee/kit/VERSION`. Testes no mesmo padrão dos atuais.

**EEEMIAD-dual (parte 2)**
- `docs/{pt,en}/05-varios-harnesses.md`: o modo dual com harnesses diferentes, neutro quanto a ferramenta (papéis, worktree por papel, handoff no repositório, H1–H6 como regras gerais). O herdr entra como **instância de referência**, numa seção com os comandos e a versão testada.
- Charter: campo `roles:` com papel, harness, modelo, worktree e modo de permissão.
- Templates: `handoff`, para a linha curta mais o caminho do pacote.
- Playbooks com a regra H1 explícita. Adaptadores com o hook que nega os subcomandos proibidos.
- ROADMAP: v0.5.0 "Vários harnesses" (antes de Profundidade, que vira v0.6.0, e Medição, que vira v0.7.0). A pendência v0.4.0 (segunda ferramenta) fecha pelo piloto.

---

## 7. Validação: a adoção é um arco

```yaml
arc_id: DUAL-ARC-001
propriedade: >
  Uma rodada completa do modo dual (brief → reality-check → implementação → oráculo → conferência)
  roda entre pelo menos dois harnesses de fornecedores diferentes, com todo handoff em arquivo do
  repositório, e nenhum agente responde a um estado blocked de outro.
refutação: >
  Um handoff cujo conteúdo só existiu numa tela; um agente que conseguiu send-keys/send-text/run
  num pane de outro; um "pronto" aceito com o gate vermelho; um oráculo cuja worktree continha a implementação.
flag: DUAL_TRANSPORT ∈ {manual, herdr}   # manual = operador copia caminhos entre sessões (o modo atual)
piloto: arquivo-geral · arco do orçamento p95 da por-expurgo (pendência 8 do STATE, decisão do operador)
```

| Fase | O que | Evidência esperada |
|---|---|---|
| **P1** | Instalar o herdr (pacote, versão fixada), revisar o diff do `integration install`, criar as worktrees por papel e rodar uma tarefa local fechada (pacote do dual 02) | `herdr --version`; o diff dos arquivos de configuração; o pacote e o relatório em `eee/handoff/` |
| **P2** | Hook H1 em cada harness; probe: um agente tenta `send-keys` num pane bloqueado | Vermelho com o hook ligado, verde sem ele; os dois registrados no diário |
| **P3** | Arco real do p95 com oráculo de fornecedor diferente. Contar quantos defeitos o oráculo e o conferente pegam e quantas rodadas cada etapa leva (eventos do socket) | Contagem n de N (lição do #66 do arquivo-geral: nada de concluir a partir de um punhado de verdes) |
| **P4** | Decidir: herdr vira instância de referência (`DUAL_TRANSPORT=herdr`) ou fica `manual` | Charter fechado com `done@tier` e decisão do operador no `decisions-operator.md` |

**O que não está provado:**
- que a independência entre fornecedores pega mais defeitos (só P3 responde);
- que a detecção de estado funciona com OpenCode e Copilot CLI nesta máquina;
- que o hook H1 é possível em todo harness (o Claude Code tem hooks de pré-execução; os outros precisam ser verificados).

---

## 8. Decisões pedidas ao operador

1. Aprovar a **parte 1** (modo dual no EEEMIAD e `eee_init --dual`), que não depende do herdr.
2. Aprovar o **arco piloto DUAL-ARC-001** com o herdr TUI, e decidir:
   - se ele roda no arquivo-geral, no arco do p95;
   - quais harnesses e modelos ocupam cada papel;
   - `manifest_check` ligado ou desligado.
3. Autorizar a **instalação do herdr** nesta máquina. O piloto também é escrita no ambiente do usuário, porque as integrações editam a configuração de cada harness.
