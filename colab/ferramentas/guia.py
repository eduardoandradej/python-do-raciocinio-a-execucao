# Guia de uso da trilha: "Como usar", "O que é o quê", "Relembre da aula" e "Na sua realidade".
# Usado por trilha.py (notebooks) e gerar_paginas.py (página do GitHub).

COMO_USAR = """\
**A ideia:** ler com calma, **relembrando cada ponto visto em aula** e pensando na **sua realidade de trabalho**. O caso é fictício, mas os problemas (registros, prazos, pendências, conferências) são os do dia a dia. Ligar o código ao que você já faz é o que torna o conceito fácil de entender.

Roteiro sugerido para cada capítulo:

1. **🔁 Relembre da aula.** Leia os pontos-chave do módulo (e, se quiser, o módulo no GitHub). Tente lembrar o exemplo visto em aula antes de seguir.
2. **📖 Leia a história** pensando: *"onde isso aparece no meu trabalho?"* Os quadros **🏢 Na sua realidade** ajudam nessa ponte.
3. **🔮 Preveja** o resultado antes de executar. Errar a previsão faz parte: é onde se aprende.
4. **▶️ Execute** a célula (no Colab) ou abra o bloco **▶️ Resultado** (nesta página) e compare com a sua previsão.
5. **📘 Aprenda sobre** explica o que cada parte do código representa.
6. **💬 Código comentado** mostra o mesmo código com um comentário em português em cada linha. O código principal fica limpo, como se escreve de verdade; o comentado fica recolhido para consulta.
7. **🧪 Experimente** nos formulários: mude um valor, execute de novo e explique a diferença.
8. **🛠️ Construa** a célula pedida e confira com a célula ✅.
9. **🧾 Separe** o que é registro documentado, o que é hipótese e o que é lacuna. O programa organiza; quem conclui é a avaliação profissional.
"""

O_QUE_E = """\
| Elemento | O que é | O que fazer |
|---|---|---|
| 📖 **Até aqui** | resumo do que aconteceu nos capítulos anteriores | situar-se na história |
| 🔁 **Relembre da aula** | pontos-chave do módulo do GitHub usado no capítulo | lembrar o exemplo visto em aula |
| 🏢 **Na sua realidade** | perguntas para ligar o conceito ao seu trabalho | pensar num caso seu (sem dados reais) |
| 🎬 **História** e ❓ **Problema** | o acontecimento fictício e a necessidade da equipe | entender **por que** o código é necessário |
| 🔮 **Previsão** | formulário para registrar o que você espera | responder **antes** de executar |
| ▶️ **Resultado** | a saída real do código (nesta página, recolhida) | abrir **depois** de prever |
| 📘 **Aprenda sobre** | tabela "trecho → o que representa" e o conceito | revisar o significado de cada parte |
| 💬 **Código comentado** | o mesmo código com um comentário por linha | consultar quando uma linha não ficar clara |
| 🔧 **Infraestrutura didática** | células que só desenham tabelas, cartões e gráficos | executar e **não** se preocupar com elas: não são conteúdo da aula |
| 🧪 **Formulário** (`#@param`) | campos e controles deslizantes do Colab | mudar valores e observar o efeito |
| 🛠️ **Construir** | célula para você completar | escrever o código pedido |
| ✅ **Verificação** | célula que confere sua resposta ou construção | executar depois de responder |
| 💥 **Erro de propósito** | célula que falha de propósito | ler a mensagem de erro e entender a causa |
| 🧾 **Registros · hipóteses · lacunas** | o que os dados mostram e o que **não** mostram | não confundir coincidência com conclusão |
| 🔗 **Ponte** | ligação com o mundo dos dados e com o próximo passo | ver onde o conceito leva |
| 📚 **Módulo** · **Open in Colab** | link para a teoria no GitHub · botão para abrir o capítulo no Colab | ir e voltar entre teoria e prática |
"""

# Pontos-chave dos módulos (o que foi visto em aula) e perguntas de ponte com a realidade, por capítulo.
RELEMBRE = {
    0: ["No dia a dia você já processa dados: consulta, confere, registra e decide.",
        "Python é uma **aplicação**, um interpretador, que lê as nossas instruções e pede ao sistema operacional que as execute.",
        "O ambiente da aula: Windows → WSL 2 → Ubuntu → terminal → `python3`. Aqui, o mesmo Python roda no **Colab**."],
    1: ["**Variável** é um nome que guarda um valor; `=` é atribuição (guarda), não igualdade.",
        "Cada valor tem um **tipo**: `int` (inteiro), `float` (decimal), `str` (texto) e `bool` (True/False). `type()` mostra o tipo.",
        "`None` é ausência de valor; `0`, `False` e `\"\"` são outra coisa.",
        "**Operadores** aritméticos (`+ - * / // %`) calculam; os de comparação (`== != < > <= >=`) devolvem True ou False.",
        "`\"10\" + \"10\"` junta textos; `10 + 10` soma números. Para converter: `int()`, `float()`, `str()`."],
    2: ["`se … então … senão` em português vira `if / elif / else` em Python.",
        "A condição é uma expressão que resulta em **True** ou **False**; `and`, `or` e `not` combinam condições.",
        "O **recuo** (indentação) define o que está dentro de cada bloco.",
        "Ordem importa: o primeiro teste verdadeiro é o que executa; os demais são ignorados."],
    3: ["`enquanto` (`while`) repete **enquanto** a condição for verdadeira; `para` (`for`) repete **para cada** item.",
        "**Contador** soma 1 a cada caso; **acumulador** soma valores. Ambos começam em 0 **antes** do laço.",
        "Todo `while` tem início, condição e **atualização**: sem atualizar, a repetição não termina.",
        "`for ... in range(n)` repete n vezes, com os números de 0 a n-1."],
    4: ["**Lista** guarda vários valores em ordem, entre `[ ]`, e pode ser alterada.",
        "Posições (índices) começam em **0**; `[-1]` é o último item.",
        "`append()` acrescenta no fim; `len()` conta os itens; `in` testa se um item está na lista."],
    5: ["**Tupla** é como uma lista, mas **não pode ser alterada**: usa `( )`.",
        "Serve para registros fixos, como (horário, local).",
        "Desempacotar: `for hora, local in registros:` separa os campos de cada tupla."],
    6: ["**Dicionário** guarda pares **chave: valor**, entre `{ }`.",
        "Acesso pela chave: `d[\"chave\"]`; `get(chave, padrão)` evita erro quando a chave não existe.",
        "`keys()`, `values()` e `items()` percorrem chaves, valores ou pares.",
        "Contar por categoria: `d[c] = d.get(c, 0) + 1`."],
    7: ["Estruturas se combinam: **lista de dicionários** é a forma mais comum de uma tabela de registros.",
        "Cada dicionário é uma linha (um registro); cada chave é uma coluna (um campo).",
        "Percorra com `for registro in lista:` e acesse os campos com `registro[\"campo\"]`."],
    8: ["Primeiro o **algoritmo em português**, depois a tradução linha a linha para Python.",
        "A mensagem de erro diz o **tipo** (`NameError`, `TypeError`, `ValueError`, `IndexError`, `KeyError`…) e a **linha**.",
        "Ler o erro é parte do trabalho: ele aponta o que corrigir."],
    9: ["Os mesmos padrões resolvem problemas de áreas diferentes: **percorrer, testar, contar, acumular, agrupar**.",
        "Contador, acumulador, maior valor e contagem por categoria aparecem em qualquer rotina administrativa.",
        "Um programa pequeno e claro vale mais que um grande e confuso."],
    10: ["Dado → informação → conhecimento: o programa **organiza e resume**; a interpretação é humana.",
         "Integrar registros de várias áreas exige **identificadores consistentes**.",
         "`if` não é Inteligência Artificial: é uma regra escrita por alguém. Ferramentas de dados apoiam, mas não substituem a avaliação profissional."],
    11: ["`def nome(parametros):` cria a função; ela só trabalha quando é **chamada** com argumentos.",
         "`return` **devolve** o valor e encerra a função; **`print` não é `return`** (sem `return`, a função devolve `None`).",
         "As variáveis de dentro **ficam dentro**. Cada passo do algoritmo, uma função; cada função, testada com `assert`."],
}

REALIDADE = {
    0: ["Que tarefa repetitiva do seu trabalho (conferir, contar, somar, listar) segue sempre os mesmos passos?",
        "Nessa tarefa, o que é a **entrada**, o que é o **processamento** e o que é a **saída**?"],
    1: ["Quais campos de um registro da sua área são **texto**, quais são **número** e quais são **sim/não**?",
        "Que intervalo de tempo você calcula com frequência (horas, prazos, dias)?"],
    2: ["Que regra do seu trabalho tem a forma *se … então … senão* (prazo, campo obrigatório, situação de um documento)?",
        "O que acontece quando duas condições valem ao mesmo tempo? Qual deve ser testada primeiro?"],
    3: ["O que você **conta** e o que você **soma** no fim de um plantão ou de uma semana?",
        "Em que tarefa você repete o mesmo passo para cada item de uma relação?"],
    4: ["Que relações você mantém em ordem (materiais, documentos, pendências)? Onde a ordem importa?",
        "Quando um item muda de situação, como você atualiza a relação hoje?"],
    5: ["Que informações do seu trabalho **não devem mudar** depois de registradas (data e hora de um ato, um identificador)?",
        "Como você organiza acontecimentos em ordem cronológica?"],
    6: ["Que informação você consulta **pelo nome ou pelo código** (número do procedimento, tipo de material)?",
        "Que contagem por categoria você faz (por tipo, por situação, por unidade)?"],
    7: ["Pense numa planilha da sua área: quais seriam as **linhas** (registros) e as **colunas** (campos)?",
        "Onde aparecem campos repetidos ou faltantes que um programa poderia conferir?"],
    8: ["Que procedimento seu você conseguiria escrever **passo a passo em português** antes de pensar em Python?",
        "Quando um sistema mostra um erro, que informação dele ajuda você a corrigir?"],
    9: ["Qual destes padrões mais se parece com a rotina do seu setor: contar, somar, achar o maior, agrupar?",
        "Que resumo de fim de turno ou de semana poderia ser montado automaticamente a partir dos registros?"],
    10: ["Que decisão do seu setor depende de dados de **outras** áreas? Que identificador liga esses dados?",
         "Onde termina o que o programa pode organizar e começa o que só a avaliação profissional pode concluir?"],
    11: ["Que conferência você repete toda semana e poderia ganhar um **nome** (uma função) escrita uma única vez?",
         "Que valores **conhecidos** (caso comum, caso vazio, caso no limite) você usaria para testar essa conferência antes de confiar nela?"],
}

def bloco_relembre(i):
    pontos = "\n".join(f"- {p}" for p in RELEMBRE[i])
    perguntas = "\n".join(f"- {p}" for p in REALIDADE[i])
    return (f"> **🔁 Relembre da aula**\n>\n" + "\n".join("> " + l for l in pontos.split("\n")) +
            f"\n\n> **🏢 Na sua realidade** (pense num caso seu; não use dados reais)\n>\n" + "\n".join("> " + l for l in perguntas.split("\n")))

def bloco_comentado(codigo_comentado):
    return (f"<details><summary><b>💬 Código comentado</b> (o mesmo código, com um comentário em cada linha)</summary>\n\n"
            f"```python\n{codigo_comentado}\n```\n\n</details>")
