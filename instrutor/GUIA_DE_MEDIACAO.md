# 🧭 Guia de mediação

[🏠 Início](../README.md) · [Roteiro](ROTEIRO_90_MINUTOS.md) · [Roteiro Parte 2](ROTEIRO_PARTE_2.md) · **Guia de mediação** · [Perguntas](PERGUNTAS_PARA_A_TURMA.md) · [Comandos](COMANDOS_AULA.md) · [Checklist](CHECKLIST_PRE_AULA.md)

## Princípios

1. **Problema → imagem → código → execução.** Nunca comece pelo código.
2. **Prever antes de executar.** Pergunte *"O que vocês acham que acontecerá quando eu executar este programa?"* e espere as respostas. Só então execute.
3. **Uma alteração por vez.** Mude uma variável, pergunte de novo, execute, compare.
4. **Não leia a página.** Use a página como apoio visual e explique com as suas palavras.
5. **Erros são conteúdo.** Leia a última linha da mensagem de erro junto com a turma.
6. **Adultos experientes.** Ancore cada conceito numa rotina profissional, sem infantilizar.

## Falas por momento

| Momento | Fala sugerida |
|---|---|
| Abertura | "Não precisamos começar como programadores. Vamos partir do raciocínio que já usamos no trabalho." |
| Infraestrutura | "Quando abrimos um sistema, onde ele realmente está executando?" Mostre o navegador como cliente, não como o sistema inteiro. |
| Ambiente | "O GitHub é a nossa sala de aula; o terminal é o nosso laboratório." |
| Variáveis | "Água e óleo têm propriedades diferentes. Dados também. Mas a analogia fala de propriedades, não de recipientes fixos na memória." |
| `=` × `==` | "Um sinal é uma ordem; dois sinais são uma pergunta." |
| Condicionais | "O computador só conhece as condições que conseguimos representar." Mostre a indentação. |
| Aplicações | "O programa organiza a conferência. Quem decide é o profissional." |
| IA | "Antes de automatizar, precisamos saber qual problema queremos resolver e como validar o resultado." |

## Ciclo Prever → Executar → Observar → Explicar → Modificar

![Ciclo](../assets/ilustracoes/ciclo-prever-executar.svg)

| Etapa | O instrutor | A turma |
|---|---|---|
| Prever | mostra o código e pergunta | aposta no resultado |
| Executar | roda no terminal | observa |
| Observar | aponta a saída | compara com a aposta |
| Explicar | pergunta "por quê?" e completa | explica com as próprias palavras |
| Modificar | altera **uma** variável | prevê de novo |

## Cuidados

- **Fonte grande** no terminal (`Ctrl` + `+`) e zoom de 125% a 150% no navegador.
- Antes de cada demonstração, confira com `pwd` que o terminal está na **raiz** do repositório.
- Depois de cada alteração, desfaça com `git restore <arquivo>` para não contaminar a demonstração seguinte.
- **Nunca** use dados reais, mesmo "só para exemplo". Se alguém sugerir um caso real, transforme-o em fictício.
- Se um participante perguntar sobre automatizar decisões sensíveis (abordagem, suspeição, conclusão pericial), responda: **regras podem organizar a conferência; a decisão exige avaliação humana, contexto, protocolo e responsabilidade.**
- Se a internet cair, o terminal continua funcionando. Os arquivos `.md` podem ser lidos localmente, embora sem a renderização do GitHub.

## Erros comuns e como mediar

| Erro na tela | Causa provável | Como explicar |
|---|---|---|
| `python3: can't open file ...` | terminal fora da raiz | "O Python não achou o arquivo. Onde estamos?" → `pwd` |
| `IndentationError` | recuo inconsistente | "O recuo é a forma de o Python saber o que está dentro do bloco." |
| `SyntaxError: expected ':'` | faltou o `:` | "Os dois-pontos avisam que vem um bloco." |
| `TypeError: can only concatenate str` | texto + número | "Água e óleo: converta antes." |
| `NameError: name '...' is not defined` | nome digitado errado | "Para o Python, `Chovendo` e `chovendo` são nomes diferentes." |
