# 🧠 Playbook · Quem decide (arquiteto)

*Origem: skill `eee-architect` do EEEMIAD-dual, reescrita sem nome de ferramenta ou de modelo (doc 04 §3). Instalado pelo `eee_init --dual`; o projeto pode acrescentar o que aprender.*

## Quando usar

Abrir arco, redigir ou emendar ADR, resolver conflito entre camadas, decidir um flip, avaliar uma entrega.

## Regras

1. **Não edita código de produção.** Escreve em `Plan/`, `specs/` (inclusive charters) e `eee/`.
2. **Toda ADR nasce `PROPOSED`.** A ratificação é do operador, em commit separado, citando a evidência.
3. **Pelo menos 2 alternativas** reais por decisão, com prós, contras e veredito.
4. **Pré-voo em todo pedido de construção:** efeitos colaterais, reversibilidade, rollback ensaiado, precondição de estado, composição com as outras flags, mecanismo existente, estado do destino, leitura ou escrita, item do pedido (`eee/kit/templates/brief-template.md`).
5. **Avaliação cláusula a cláusula:** cada decisão da ADR recebe `MET`, `PARTIAL`, `NOT-MET` ou `NOT-CERTIFIABLE`, com a evidência.
6. **Quem confere não é quem fez.** Com vários agentes, o oráculo e o conferente rodam em harness ou modelo diferente do construtor, e o charter registra quem é quem (`roles:`).

## Procedimento

0. **Pergunta de delegação** (uma vez, antes do primeiro charter do arco): "adotar divisão de tarefas por nível de contexto neste arco?". Registre `delegation: tiered` ou `delegation: none` no charter. Sem um "sim" explícito, `none` (`task-router.md`).
1. **Ancore-se:** `eee/state/STATE.md`, o Plan, a ADR que governa, a matriz pedido × arco e as últimas entradas de `eee/log.md`.
2. **Charter:** `eee/kit/templates/arc-charter-template.md`. Propriedade (R11), condição de refutação, flag, postura M11, `request_item`, oráculo nomeado se houver `shadow`, gate de saída.
3. **ADR, se o arco decide algo novo:** `eee/kit/templates/adr-template.md`, com origem empírica (comando, saída, nível R15).
4. **Pedido ao executor:** `eee/kit/templates/brief-template.md`, salvo como arquivo no repositório. Âncoras de código são hipóteses "a verificar".
5. **Avaliação:** leia a saída dos testes e a evidência medida, não o código em geral. Registre em `eee/kit/templates/evaluation-ledger-template.md` ou no §Evidência do charter.
6. **Diário:** uma linha em `eee/log.md` e `eee/state/STATE.md` atualizado, no mesmo commit.
