# 🎛️ 05 · Vários harnesses no mesmo projeto

*O modo dual com agentes de ferramentas e modelos diferentes trabalhando no mesmo repositório, coordenados por um multiplexador de terminais. O herdr é a instância de referência*

> [!NOTE]
> Os papéis (quem decide, constrói, escreve o oráculo e confere) estão no [doc 01](01-dual-agent-workflow.md); o pacote fechado e as duas chaves, no [doc 03](03-comunicacao-entre-sessoes.md); a instalação neutra, no [doc 04](04-instalacao-neutra.md). Este documento acrescenta o que muda quando os papéis rodam **ao mesmo tempo**, em harnesses diferentes, e alguém os coordena.

---

## 1. Por que vários harnesses

Um conferente do mesmo modelo e da mesma ferramenta do autor tende a errar onde o autor errou: lê o mesmo trecho do mesmo jeito, aceita o mesmo atalho e confia na mesma saída. A independência que o par discordável pede (R2) fica mais forte quando quem confere vem de outro fornecedor, com outro harness e outro contexto. Este é o argumento clássico da diversidade de projeto em sistemas tolerantes a falhas ([Avižienis, 1985](https://doi.org/10.1109/TSE.1985.231893)), com a ressalva que a mesma literatura mediu: versões independentes não falham de forma independente ([Knight & Leveson, 1986](https://doi.org/10.1109/TSE.1986.6312924)). Por isso a EEE não supõe o ganho: mede. Ver §7.

| Transporte | Como os pacotes andam | Quando usar |
|---|---|---|
| **manual** | o operador copia o caminho do pacote de uma sessão para outra | dois agentes, poucas trocas; nada para instalar |
| **herdr** | um orquestrador cria os panes, inicia os agentes, envia a linha com o caminho e espera o estado | três ou mais agentes, rodadas repetidas, conferência cruzada |

## 2. Regras

| # | Regra | Por quê |
|---|---|---|
| H1 | **Nenhum agente digita no terminal de outro.** Comandos que enviam teclas ou texto a outro pane são negados pela configuração do harness; onde não houver trava, a regra vale pelo playbook. | Digitar num pane bloqueado é aprovar o pedido de permissão de outro agente. A aprovação é do operador (doc 03, regra 5). |
| H2 | **Handoff em arquivo** (`eee/handoff/<arco ou rodada>/`). A mensagem leva uma linha e o caminho. | O que só existiu numa tela não é evidência. |
| H3 | **O estado do agente não é gate.** `done`, `idle` e `working` são detectados pela tela ou por integração; servem para saber quando olhar. | Um agente "pronto" pode ter entregue errado; quem decide é o verificador reexecutado. |
| H4 | **Um contexto de escrita por papel.** Na leitura, cada agente escreve só o próprio arquivo; quando houver código, cada papel ganha a sua worktree. | Escrita concorrente no mesmo arquivo apaga trabalho sem aviso. |
| H5 | **Nenhum segredo na tela.** O verificador reprova linha com forma de segredo; o histórico de panes fica desligado. | A tela de um agente é lida por outro. |
| H6 | **Superfície mínima.** Integrações que editam a configuração de cada harness só entram depois de o operador revisar o diff. | Elas mudam o comportamento da ferramenta fora deste projeto. |

## 3. Topologia

```mermaid
flowchart LR
    OP([operador]) -- responde a todo blocked --> A & B & C
    O[orquestrador] -- linha + caminho --> A[leitor A · harness 1]
    O -- linha + caminho --> B[leitor B · harness 2]
    O -- linha + caminho --> C[leitor C · harness 3]
    A -- r-A.md --> H[(eee/handoff/)]
    B -- r-B.md --> H
    C -- r-C.md --> H
    B -. confere A .-> H
    C -. confere B .-> H
    A -. confere C .-> H
```

O orquestrador não constrói nem aprova. A conferência roda em círculo (B confere A, C confere B, A confere C), sempre com harness diferente do autor.

## 4. A primeira rodada: leitura

Antes de dar trabalho a um agente novo, prove que ele leu o projeto. A rodada de leitura é barata e já exercita todas as regras.

1. **Instale:** `python3 ~/EEEMIAD/starter/eee_init.py <pasta> --herdr --harness claude,codex,antigravity`. Além do modo dual, o comando instala o playbook do orquestrador, o pacote de leitura em `eee/handoff/r1/`, o verificador `tools/eee/check_reading.py` (com o par discordável) e, para o Claude Code, a trava H1 em `.claude/settings.json`.
2. **Inicie, na pasta do projeto:** `herdr`; no primeiro pane, o orquestrador (por exemplo, `claude`); cole o prompt que o `eee_init` imprimiu.
3. **O pacote** pede a cada agente três fatos que só quem leu acerta: o comando do gate único, quantas regras duras o `AGENTS.md` tem e quais pendências estão abertas no estado. O verificador extrai os mesmos fatos do repositório na hora da conferência, sem nada fixado no código.
4. **A conferência cruzada** gera um veredito por resposta (`v-<autor>-by-<conferente>.md`). O verificador reprova o veredito do próprio autor e o de mesmo harness sem `same_family: true` declarado.
5. **Atenda você mesmo** a todo pedido de permissão que aparecer nos panes.

## 5. Configurações

| Configuração | Regra do conferente | O que a conferência prova |
|---|---|---|
| **Mista** (harnesses diferentes) | harness ≠ do autor | independência entre ferramentas e modelos |
| **Um harness, N instâncias** | instância ≠ da autora; declarar `same_family: true` | só independência de contexto; erro sistemático do modelo passa pelas duas pontas |
| **Com alternativa** (um harness aberto no lugar de qualquer papel) | harness ≠ do autor | igual à mista |

## 6. herdr como instância de referência

Testado com **herdr 0.9.5 (TUI)**, Claude Code, Codex e Antigravity, sem integrações instaladas (detecção de estado pela tela).

| Ação | Comando |
|---|---|
| guia para o agente orquestrador | `herdr --skill` (só funciona dentro do herdr) |
| iniciar um agente num pane | `herdr agent start <nome> --kind <claude\|codex\|agy\|opencode\|…> --pane <pane>` |
| enviar a linha | `herdr agent prompt <nome> "<linha>" --wait` (recusa agente bloqueado) |
| esperar | `herdr agent wait <nome> --until done` |
| ler a tela | `herdr agent read <nome>` |
| worktree por papel | `herdr worktree create` |
| **proibidos (H1)** | `herdr pane send-keys`, `pane send-text`, `pane run`, `agent send-keys` |

**Limites conhecidos:**
- No Claude Code, a trava H1 é o `deny` de `.claude/settings.json`, e o Claude Code lê esse arquivo **na pasta onde a sessão começa**. Aberto em outra pasta, o orquestrador executou o comando proibido. Para valer em qualquer pasta, a regra precisa ir para a configuração do usuário ou para um hook; é decisão do operador.
- Codex e Antigravity não receberam trava equivalente nesta versão: a regra vale pelo playbook.
- Sem integrações, um agente pode parecer ocioso com trabalho em segundo plano. Por isso H3.

## 7. O que o piloto mostrou

Uma rodada de leitura com quatro agentes (duas instâncias do Claude Code, Codex e Antigravity) num projeto real. Os defeitos, pela forma:

| Defeito | Quem pegou | Regra que ficou |
|---|---|---|
| O verificador exigia a grafia exata de um campo e reprovou duas respostas certas (o local de um segredo escrito com o tipo do recurso antes do caminho). | a comparação entre as respostas e a leitura humana | **Compare a forma, não a grafia.** O par discordável precisa de respostas certas escritas de mais de um jeito. |
| O verificador, chamado direto como o charter mandava, caiu no Python antigo da máquina e quebrou. | o conferente que seguiu o playbook à letra; os outros dois contornaram sem registrar | O script se reexecuta num Python compatível. **Prefira conferentes que seguem o comando à letra:** contornar esconde o defeito. |
| O pacote foi corrigido depois de entregue, e uma resposta foi julgada pelo contrato novo. | o conferente | **Pacote entregue não muda.** Versão nova é arquivo novo. |
| O orquestrador, aberto fora da pasta do projeto, executou o comando proibido. | o teste da trava (T3) | **Teste a trava antes de criar agentes.** |
| Duas sessões em paralelo escolheram o mesmo número de arco, item e entrada do diário pela memória local. | o `push` | **Busque o remoto antes de numerar.** O gate deve reprovar número repetido. |

Resultado da rodada: três respostas certas de três, depois da correção do verificador, e três vereditos, todos de harness diferente do autor. A trava H1 falhou fora da pasta e segurou dentro dela.

**O que não está provado:** que a independência entre harnesses pega mais defeitos **em código** (a rodada foi de leitura); que existe trava H1 em todo harness; que a detecção de estado sem integrações é confiável em todos.

## 8. Checklist

```markdown
- [ ] Orquestrador iniciado na pasta do projeto; trava H1 testada antes dos agentes (negado)
- [ ] Papéis no charter (`roles:`): nome, harness, modelo, quem confere quem
- [ ] Todo pacote e toda resposta em `eee/handoff/<rodada>/`; mensagem = linha + caminho
- [ ] Verificador do pacote com par discordável, inclusive respostas certas escritas de formas diferentes
- [ ] Conferência por harness diferente (ou `same_family: true` declarado)
- [ ] Todo `blocked` atendido pelo operador
- [ ] Charter e `eee/log.md` com o resultado, o nível R15 e o que não está provado
```
