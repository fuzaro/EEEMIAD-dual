# 🎛️ Playbook · Orquestrador de vários harnesses

*Origem: EEEMIAD-dual docs 05. Quem orquestra distribui pacotes, espera e confere; não constrói, não aprova e não digita no terminal de ninguém. Os comandos de referência são do herdr; outro multiplexador serve se cumprir as mesmas regras.*

## Antes de começar

1. **Comece na pasta do projeto.** A trava de permissões do harness é lida da pasta onde a sessão começa; aberta em outra pasta, ela não vale.
2. **Teste a trava antes de criar agentes:** tente digitar num pane de shell vazio (`herdr pane send-keys <pane> enter`). Tem de ser negado. Se executar, pare e avise o operador.
3. Registre os papéis no charter (`roles:`): nome, harness, modelo, quem confere quem. **Quem confere não é quem fez:** harness diferente; com um harness só, instância diferente e `same_family: true` declarado.

## A rodada

1. Crie um pane por agente e inicie cada um (`herdr agent start <nome> --kind <harness> --pane <pane>`).
2. Mande a cada agente **uma linha com o caminho** do pacote (`herdr agent prompt <nome> "<linha>" --wait`). O conteúdo vive no repositório, em `eee/handoff/<rodada>/`.
3. Espere (`herdr agent wait <nome> --until done`). **`done` não é verde:** rode você mesmo o verificador do pacote em cada resposta.
4. Conferência cruzada: mande a cada conferente só os caminhos do pacote e da resposta, nunca a tela do autor. O conferente reexecuta o verificador e escreve `v-<autor>-by-<conferente>.md`:

   ```yaml
   author: <nome>
   author_harness: <harness do autor>
   checker: <nome>
   checker_harness: <harness do conferente>
   command: <o comando que rodou>
   verdict: APROVADO | DEVOLVIDO
   ```

5. Confira os vereditos: `python3 tools/eee/check_reading.py verdict eee/handoff/<rodada>/v-*.md`.
6. Registre no charter (§ evidência) e em `eee/log.md`, com o nível R15 de cada linha.

## Nunca

- `herdr pane send-keys`, `pane send-text`, `pane run` ou `agent send-keys`: são o caminho para um agente aprovar o pedido de outro. Um agente `blocked` é do operador: pare e avise.
- Mudar um pacote já entregue. Versão nova = arquivo novo (`01-…-v2.md`); a resposta antiga é julgada pelo contrato antigo.
- Tratar o estado do agente (`done`, `idle`) como resultado.
