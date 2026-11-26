# 🧭 Playbook · Divisão de tarefas por nível de contexto (opcional)

*Origem: skill `eee-task-router` do EEEMIAD-dual e EEEMIAD ch. 08 §6. Os níveis são de **contexto**, não de marca de modelo: cada harness mapeia "pequeno", "intermediário" e "grande" para os modelos que tiver, no próprio adaptador.*

## Só com um "sim"

Pergunte uma vez, antes do primeiro charter do arco. Sem um "sim" explícito do operador, registre `delegation: none` e pare aqui.

## Níveis

| Nível | Alcance | Executa | Confere |
|---|---|---|---|
| Local | uma seção de spec e até dois arquivos, com gate mecânico | modelo pequeno | intermediário, **contra o gate** (`gate-checker.md`) |
| Módulo | um charter, sua spec e o código do módulo | intermediário | quem decide, nos gates (probe-and-revert, par 3) |
| Sistema | decisões: contrato, flag, ADR, conflito entre camadas, pré-voo | grande | o operador (`done@gate`) |

## Classificação de cada linha do checklist do charter (nesta ordem)

0. Precisa de credencial, rede ou máquina que só outra sessão tem → **pacote remoto** (`cross-session.md`).
1. Precisa de decisão → **sistema**.
2. Lê mais de um módulo → **módulo**.
3. Não tem gate mecânico → não pode ser local → **módulo**.
4. Senão → **local**.

O oráculo de um arco é um pacote próprio, escrito por um modelo **diferente** do que constrói, sem ler a implementação.

## Registro

Uma linha por pacote na seção "Registro de delegação" (`eee/kit/templates/evaluation-ledger-template.md`): nível, harness e modelo, gate na 1ª tentativa, tentativas, escalada, custo quando o harness informar. No fechamento, compare a taxa de escalada local com o limite do charter; acima dele, quem se corrige é a regra de classificação.
