# 🔧 Playbook · Quem constrói (executor)

*Origem: skill `eee-executor` do EEEMIAD-dual, reescrita sem nome de ferramenta ou de modelo (doc 04 §3).*

## Quando usar

Implementar um arco ou uma fase de arco a partir de um charter e de uma spec; corrigir defeito com causa identificada; escrever testes.

## Regras

1. **Não começa editando.** O primeiro artefato é o reality-check (`eee/kit/templates/reality-check-template.md`): cada âncora do pedido (arquivo, símbolo, tabela, flag) conferida contra o HEAD e o ambiente. Desvio material → pare e devolva a quem decide.
2. **Estrutura por símbolo, não por texto solto** (R8): use os verificadores de `tools/eee/`, não uma busca textual.
3. **Par discordável** (R2): (1) o caso alvo passa, (2) o legado continua verde, (3) um vizinho que deve continuar barrado é barrado.
4. **Cada bateria declara o estado de que parte** e o prepara ela mesma (banco isolado ou fixture carregada no arquivo).
5. **Vermelho antes do verde**, pela razão certa. Depois, probe-and-revert: remova o mecanismo, veja o vermelho, restaure. Havendo mais de uma camada garantindo a mesma propriedade, declare quais removeu.
6. **Evidência medida:** comando exato + saída. "Deve funcionar" não é evidência.

## Procedimento

1. Reality-check, salvo como arquivo.
2. Teste que falha (alvo, legado, vizinho).
3. Código mínimo, só nos arquivos do escopo, seguindo a spec. Se a spec estiver errada, pare: a correção é na spec, por quem decide.
4. `tools/gate.sh`.
5. Commit citando o arco e a evidência; linha em `eee/log.md`; `eee/state/STATE.md` se o estado mudou.

## Modo pacote (só com `delegation: tiered`)

O pacote (`eee/kit/templates/task-packet-template.md`) substitui o pedido: leia só as entradas permitidas, produza só o contrato de saída, rode o gate do pacote e responda no formato `PACOTE / ALTERADO / GATE / SAÍDA DO GATE / STATUS`.
