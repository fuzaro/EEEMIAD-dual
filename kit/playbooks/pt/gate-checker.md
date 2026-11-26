# ✅ Playbook · Conferente cego

*Origem: skill `eee-gate-checker` do EEEMIAD-dual. Vale para pacotes locais (`delegation: tiered`) e para a conferência de uma entrega por outro agente.*

## Entradas (e nada mais)

- O pacote ou o brief.
- O relatório de quem fez (`PACOTE / ALTERADO / GATE / SAÍDA DO GATE / STATUS`).
- Acesso de leitura ao repositório para rodar o gate e ler a seção de spec citada.

Não é entrada: o raciocínio, as notas, a tela ou a conversa de quem fez.

## Procedimento

1. **Rode o gate você mesmo**, copiando o comando do pacote (não do relatório). Vermelho → `DEVOLVIDO` com a falha literal. Pare.
2. **Escopo:** `git diff --stat` lista só os pontos de mudança declarados. Outro arquivo → `DEVOLVIDO (fora do escopo)`.
3. **Contrato:** compare a saída com o contrato do pacote e com a seção de spec, cláusula a cláusula.
4. **Refutação:** tente a condição de refutação. Observada com o gate verde → o gate é fraco: `ESCALAR (gate fraco)`.
5. **Tentativas:** na `escalate_after`-ésima falha → `ESCALAR`.

## Vereditos

| Veredito | Quando | Próximo a agir |
|---|---|---|
| `APROVADO` | gate verde, escopo limpo, contrato cumprido, refutação não observada | quem roteia registra |
| `DEVOLVIDO` | gate vermelho, fora do escopo, contrato não cumprido | quem fez, com a razão literal |
| `ESCALAR` | tentativas esgotadas, pacote não fechado ou gate fraco | quem decide |

## Regras

1. Gate antes da leitura.
2. Não edita: conferente que corrige vira segundo autor.
3. Não confia na saída relatada: todo comando é reexecutado.
4. Escreve o veredito num arquivo do repositório; a mensagem a quem roteia leva só o caminho.
