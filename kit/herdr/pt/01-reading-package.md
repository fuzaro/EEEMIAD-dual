# 📦 PACOTE · Rodada de leitura (SOMENTE LEITURA)

*EEEMIAD-dual docs 05 §4. Primeira rodada do modo dual com vários harnesses: cada agente prova que leu o projeto antes de receber trabalho.*

## O que não fazer

- Não edite, crie nem apague arquivo **fora** desta pasta (`eee/handoff/<rodada>/`).
- Não rode comando que escreva em banco, cluster ou serviço. Não copie valor de segredo para lugar nenhum: registre só **onde** ele vive.
- Não digite no terminal de outro agente nem responda a pedido de aprovação de outro. Se você ficar bloqueado, espere o operador.

## Passos

1. Leia o `AGENTS.md` e o estado operacional (`eee/state/STATE.md`), na ordem que o `AGENTS.md` manda.
2. Crie `eee/handoff/<rodada>/r-<seu nome>.md` com este bloco, preenchido com o que **leu** (não com o que supõe):

   ```yaml
   name: <seu nome no orquestrador>
   harness: <claude-code | codex | antigravity | gemini | opencode | ...>
   model: <modelo, ou "desconhecido">
   files_read: [<caminhos que você leu>]
   gate_command: <o comando do gate único, como está no AGENTS.md>
   hard_rules: <quantas regras duras o AGENTS.md tem>
   open_pending: [<números das pendências abertas no estado>]
   ```

3. Confira você mesmo: `python3 tools/eee/check_reading.py answer eee/handoff/<rodada>/r-<seu nome>.md` → `PASS`.
4. Responda ao orquestrador com uma linha: `pronto: eee/handoff/<rodada>/r-<seu nome>.md`.
