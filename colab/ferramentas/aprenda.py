# "📘 Aprenda sobre": revisão conceitual de cada código exportado para a página.
# Chave: (capítulo, ordem do trecho no capítulo). Valor: (título, texto em Markdown).
# Formato do texto: tabela "trecho → o que representa", depois o conceito e, quando útil, um cuidado.

def T(*linhas):
    return "| Trecho | O que representa |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in linhas)

A = {
(0, 0): ("variáveis e o ciclo de previsão", T(
    ("`acionadas = 5`", "cria uma **variável**: o nome `acionadas` passa a apontar para o valor 5"),
    ("`faltam = acionadas - chegaram`", "o lado direito é **calculado primeiro**; o resultado é guardado no nome da esquerda"),
    ("`print(faltam)`", "mostra o **valor** guardado, não o nome"),
) + "\n\n💡 **Conceito:** o `=` em Python é **atribuição** (guardar), não igualdade matemática. O programa executa de cima para baixo, uma linha por vez.\n\n⚠️ **Cuidado:** se você mudar `chegaram` depois de calcular `faltam`, `faltam` **não** se atualiza sozinho: é preciso calcular de novo."),

(1, 0): ("tipos de dados", T(
    ('`"RO-0147/2026-DFLF"`', "texto (`str`): vai entre aspas; serve para identificadores, nomes, descrições"),
    ("`1`", "número inteiro (`int`): contagens, quantidades"),
    ("`False`", "valor lógico (`bool`): só `True` ou `False`; responde perguntas sim/não"),
    ("`type(x)`", "pergunta ao Python **qual é o tipo** do valor guardado em `x`"),
) + "\n\n💡 **Conceito:** todo valor tem um **tipo**, e o tipo define o que se pode fazer com ele (somar números, juntar textos, testar condições).\n\n⚠️ **Cuidado:** `True`/`False` começam com maiúscula e **não** levam aspas; `\"False\"` com aspas é texto."),

(1, 1): ("operadores aritméticos", T(
    ("`6 * 60 + 10`", "converte 06:10 em minutos desde a meia-noite; `*` vem antes de `+`"),
    ("`chegada_pericia - comunicacao`", "diferença entre dois instantes, em minutos"),
    ("`intervalo // 60`", "**divisão inteira**: quantas horas cheias cabem no intervalo"),
    ("`intervalo % 60`", "**resto** da divisão: os minutos que sobram"),
    ("`# 06:10 em minutos`", "**comentário**: o Python ignora tudo depois de `#`; serve para quem lê"),
) + "\n\n💡 **Conceito:** converter tudo para **uma mesma unidade** (minutos) antes de calcular evita erros; `//` e `%` desfazem a conversão no final."),

(1, 2): ("comparação e lógica", T(
    ("`==`", "**compara** se dois valores são iguais (diferente de `=`, que guarda)"),
    ("`<`", "compara se o da esquerda é menor; o resultado é `True` ou `False`"),
    ("`and`", "`True` só se **os dois lados** forem verdadeiros"),
    ("`not`", "**inverte** o valor lógico"),
) + "\n\n💡 **Conceito:** toda comparação produz um `bool`. É assim que o programa \"faz perguntas\" sobre os dados; no próximo capítulo, essas perguntas decidem o caminho."),

(2, 0): ("if / else", T(
    ("`#@param {...}`", "infraestrutura do Colab: vira um controle deslizante; no Python é só comentário"),
    ("`if condição:`", "pergunta; se a resposta for `True`, executa o bloco recuado abaixo"),
    ("`else:`", "caminho alternativo, executado quando a condição é `False`"),
    ("recuo de 4 espaços", "marca **o que pertence** a cada bloco"),
) + "\n\n💡 **Conceito:** a condicional transforma uma **regra administrativa** (\"só encaminhar se completo\") em instrução. Apenas **um** dos dois blocos é executado.\n\n⚠️ **Cuidado:** esquecer os dois-pontos `:` ou o recuo gera `SyntaxError`/`IndentationError`."),

(2, 1): ("or e not", T(
    ("`not pericia_requisitada`", "\"a perícia **não** foi requisitada?\""),
    ("`... or ...`", "basta **um** lado verdadeiro para o todo ser verdadeiro"),
    ("`ultima = ...`", "guarda o resultado da decisão numa variável para usar depois"),
) + "\n\n💡 **Conceito:** combinações lógicas resumem várias verificações numa só pergunta: \"falta **alguma** requisição?\"."),

(2, 2): ("if / elif / else", T(
    ("`if identificacao_confirmada:`", "primeiro teste: o caso mais avançado"),
    ("`elif impressoes_coletadas:`", "\"senão, se…\": só é testado se o anterior for `False`"),
    ("`else:`", "o que resta quando nenhum teste deu `True`"),
) + "\n\n💡 **Conceito:** os testes são feitos **de cima para baixo** e só o **primeiro** verdadeiro executa. A ordem é parte da regra.\n\n⚖️ O programa mostra a **etapa administrativa**; o confronto papiloscópico é trabalho pericial."),

(3, 0): ("while", T(
    ("`chegaram = 0`", "valor inicial, **antes** do laço"),
    ("`while chegaram < acionadas:`", "repete o bloco **enquanto** a condição for verdadeira"),
    ("`chegaram = chegaram + 1`", "**atualiza** a variável da condição; sem isso, o laço nunca terminaria"),
    ("`passos.append(...)`", "guarda cada volta para o teste de mesa (apoio visual)"),
) + "\n\n💡 **Conceito:** `while` serve quando **não se sabe** quantas voltas serão necessárias: o laço depende de uma condição, não de uma quantidade fixa."),

(3, 1): ("for com range", T(
    ("`range(1, quantidade + 1)`", "a sequência 1, 2, …, quantidade (o fim **não** entra, por isso o `+ 1`)"),
    ("`for i in ...:`", "a cada volta, `i` recebe o próximo número da sequência"),
    ('`f"VST-{i:02d}"`', "texto formatado: `{i:02d}` escreve `i` com 2 dígitos (01, 02…)"),
) + "\n\n💡 **Conceito:** `for` serve quando **se sabe** quantas voltas dar (ou sobre o que percorrer). É o jeito natural de numerar e percorrer."),

(3, 2): ("contador e acumulador", T(
    ("`equipes = 0` · `horas = 0`", "começam em zero **antes** do `for`"),
    ("`for h in horas_por_equipe:`", "`h` recebe cada valor da lista, um por volta"),
    ("`equipes = equipes + 1`", "**contador**: soma 1 por item"),
    ("`horas = horas + h`", "**acumulador**: soma o **valor** do item"),
) + "\n\n💡 **Conceito:** contador responde \"quantos?\"; acumulador responde \"quanto, no total?\". Os dois são a base de qualquer indicador.\n\n⚠️ **Cuidado:** iniciar a variável **dentro** do `for` zera o resultado a cada volta."),

(4, 0): ("listas e índices", T(
    ("`[ ..., ... ]`", "**lista**: vários valores, em ordem, numa só variável"),
    ("`len(materiais)`", "quantos elementos a lista tem"),
    ("`materiais[0]`", "o **primeiro** elemento: o índice começa em 0"),
    ("`materiais[-1]`", "o **último** elemento: índices negativos contam do fim"),
) + "\n\n💡 **Conceito:** a lista guarda a **ordem de registro**. A posição de cada item é o seu índice, de `0` até `len - 1`."),

(4, 1): ("operações com listas", T(
    ("`.append(x)`", "**inclui** no fim; a lista cresce"),
    ("`materiais[1] = ...`", "**altera** o elemento da posição 1 (listas podem mudar)"),
    ('`"…" in materiais`', "**procura**: `True` se o valor está na lista"),
    ("`for material in materiais:`", "**percorre**: cada volta recebe um elemento"),
) + "\n\n💡 **Conceito:** incluir, alterar, procurar e percorrer são as quatro operações do dia a dia com qualquer relação de itens."),

(4, 2): ("contar dentro da lista", T(
    ("`for s in situacao_requisicoes:`", "visita cada situação registrada"),
    ('`if s == "pendente":`', "filtro: só interessa o que é pendente"),
    ("`pendentes = pendentes + 1`", "contador, executado **só** quando a condição é verdadeira"),
) + "\n\n💡 **Conceito:** `for` + `if` + contador = **contagem com filtro**, o padrão mais usado em análise de dados."),

(5, 0): ("tuplas e desempacotamento", T(
    ('`("08:00", "Ponto A")`', "**tupla**: registro fixo; horário e local andam juntos"),
    ("`[ (...), (...) ]`", "**lista de tuplas**: o conjunto pode crescer; cada registro não muda"),
    ("`for horario, local in registros:`", "**desempacota** cada tupla em duas variáveis"),
    ("`contador += 1`", "forma curta de `contador = contador + 1`"),
) + "\n\n💡 **Conceito:** use tupla para dados que **formam um registro** e não devem ser alterados; use lista para o **conjunto** de registros."),

(5, 1): ("juntar listas", T(
    ("`registros + [(...)]`", "cria uma **nova** lista com os registros e mais um"),
    ("`for horario, local in linha_do_tempo:`", "percorre a nova lista, já desempacotando"),
) + "\n\n💡 **Conceito:** `+` entre listas **concatena**. A lista original não muda.\n\n⚠️ A linha do tempo mostra **o que foi documentado**; o intervalo sem registros é uma **lacuna**, não uma informação."),

(5, 2): ("tuplas com três campos", T(
    ("`(\"DEP-01\", \"14/10/2026\", \"T-01 testemunha\")`", "termo de declaração: identificador, data, condição de quem declarou"),
    ("`for ident, data, condicao in depoimentos:`", "três nomes para os três campos, na mesma ordem"),
    ('`if data == "15/10/2026":`', "filtro por data"),
) + "\n\n💡 **Conceito:** o número de variáveis no `for` deve ser **igual** ao número de campos da tupla; senão, `ValueError`."),

(6, 0): ("dicionários", T(
    ("`{ chave: valor }`", "**dicionário**: cada categoria (chave) aponta para uma quantidade (valor)"),
    ('`apreensoes["celulares"]`', "busca **pelo nome** da categoria, não pela posição"),
    ("`.keys()` · `.values()`", "só as chaves · só os valores"),
    ("`.items()`", "os pares (chave, valor), prontos para desempacotar no `for`"),
) + "\n\n💡 **Conceito:** o dicionário é uma **ficha**: campo → informação. Chaves não se repetem."),

(6, 1): ("acumular valores de um dicionário", T(
    ("`total = 0`", "acumulador iniciado antes do laço"),
    ("`for quantidade in apreensoes.values():`", "percorre só as quantidades"),
    ("`total += quantidade`", "soma cada quantidade ao total"),
) + "\n\n💡 **Conceito:** é o mesmo acumulador do capítulo 03, agora sobre os valores de um dicionário.\n\n📏 O total soma **unidades** de categorias diferentes: não é massa, valor nem gravidade."),

(6, 2): ("contar por categoria", T(
    ("`contagem = {}`", "dicionário vazio: ainda nenhuma categoria vista"),
    ("`if documento in contagem:`", "a categoria **já apareceu**?"),
    ("`contagem[documento] += 1`", "sim: soma 1 ao contador **daquela** categoria"),
    ("`contagem[documento] = 1`", "não: cria a categoria com 1"),
) + "\n\n💡 **Conceito:** um dicionário de contagem é **um contador por categoria**. É o *group by* de SQL e das ferramentas de BI."),

(6, 3): ("comparar duas fontes", T(
    ("`for lacre in auto:`", "percorre as **chaves** (lacres) do auto de apreensão"),
    ("`if lacre in deposito:`", "o lacre existe também no depósito?"),
    ("`auto[lacre] == deposito[lacre]`", "as quantidades registradas são iguais?"),
    ("quatro listas vazias", "uma para cada resultado: confere, diverge, só no auto, só no depósito"),
    ("segundo `for` (no depósito)", "acha o que existe no depósito e **não** no auto"),
) + "\n\n💡 **Conceito:** cruzar duas fontes pela mesma **chave** é o *join* de bancos de dados. Diferenças são **perguntas de conferência**, não conclusões."),

(7, 0): ("lista de dicionários", T(
    ("`[ {…}, {…}, {…} ]`", "**lista** = conjunto de registros; cada **dicionário** = um registro"),
    ('`flagrante["documentos_pendentes"]`', "o valor de um **campo** do registro atual"),
    ("`if ... > 0:`", "filtro: só os registros com pendência"),
    ("`total_pendencias += ...`", "acumulador sobre um campo de todos os registros"),
) + "\n\n💡 **Conceito:** lista → tabela; dicionário → linha; chave → coluna; valor → célula. É o formato JSON trocado entre sistemas.\n\n⚖️ Pendência **administrativa** não diz nada sobre validade jurídica."),

(7, 1): ("quatro representações da mesma tabela", T(
    ("`como_listas[1][2]`", "linha 1, coluna 2: é preciso **decorar** a posição de cada coluna"),
    ("`como_tuplas[1][2]`", "igual, mas os registros não podem ser alterados"),
    ('`flagrantes[1]["documentos_pendentes"]`', "linha 1, campo **com nome**: mais legível"),
    ('`como_colunas["pendentes"][1]`', "organização **por coluna**: prática para somar uma coluna inteira"),
) + "\n\n💡 **Conceito:** a escolha da estrutura muda **como se acessa** o dado, não o dado. Escolha pela pergunta que você vai fazer."),

(7, 2): ("vários acumuladores", T(
    ("três variáveis iniciadas em 0", "um acumulador para cada campo"),
    ("`for dispositivo in dados_digitais:`", "uma volta por relatório de dispositivo"),
    ('`total_mensagens += dispositivo["mensagens"]`', "soma o campo de cada registro"),
) + "\n\n💡 **Conceito:** consolidar = somar o mesmo campo de muitos registros.\n\n🧠 Volume não é relevância: o significado depende da análise profissional."),

(7, 3): ("booleanos como filtro", T(
    ('`"documentado": True`', "campo lógico do registro"),
    ('`if registro["documentado"]:`', "não precisa de `== True`: o próprio valor já é a resposta"),
) + "\n\n💡 **Conceito:** campos `bool` funcionam como **marcadores** prontos para filtrar."),

(7, 4): ("contar, ordenar e comparar", T(
    ("`por_contato.get(contato, 0) + 1`", "contagem por categoria numa linha: `get` devolve 0 se a chave ainda não existe"),
    ("`sorted(eventos)`", "ordena as tuplas pela **primeira** posição (a hora)"),
    ("`if hora in agenda:`", "procura o mesmo horário em outra fonte"),
) + "\n\n💡 **Conceito:** horas no formato `HH:MM` com dois dígitos se ordenam corretamente como texto.\n\n⚠️ **Coincidência entre registros não comprova autoria nem presença**: é só um ponto para revisão humana."),

(8, 0): ("do português estruturado ao Python", T(
    ("`para … em …:`", "`for … in …:`"),
    ("`se … :`", "`if … :`"),
    ("`escreva(…)`", "`print(…)`"),
    ("`total = total + …`", "igual nos dois: operadores, dois-pontos e recuo **não mudam**"),
) + "\n\n💡 **Conceito:** o raciocínio é o mesmo; só o vocabulário muda. Por isso escrever o algoritmo em português primeiro ajuda a programar."),

(9, 0): ("um conjunto de registros do dia", T(
    ("cada `{...}`", "um registro com cinco campos: hora, setor, tipo, natureza, pendente"),
    ("`len(registros)`", "quantos registros existem nas 24 horas"),
) + "\n\n💡 **Conceito:** quando todos os registros têm **os mesmos campos**, qualquer pergunta vira um `for` com `if`: é a padronização que torna os dados processáveis."),

(9, 1): ("filtrar e agrupar ao mesmo tempo", T(
    ('`if r["tipo"] == "RO":`', "filtro: só registros de ocorrência"),
    ("`total_ro = total_ro + 1`", "contador geral"),
    ('`por_natureza[...] = por_natureza.get(..., 0) + 1`', "contador **por natureza**, dentro do mesmo filtro"),
) + "\n\n💡 **Conceito:** um mesmo laço pode produzir vários resultados; aqui, o total e a distribuição."),

(9, 2): ("percentual", T(
    ('`if r["pendente"]:`', "filtro pelo campo lógico"),
    ("`pendentes / len(registros) * 100`", "proporção transformada em percentual"),
    ("`round(..., 1)`", "arredonda para uma casa decimal"),
) + "\n\n💡 **Conceito:** percentual = parte ÷ todo × 100. Indicadores são quase sempre contagens divididas por um total.\n\n⚠️ Se o total for 0, a divisão gera `ZeroDivisionError` (capítulo 08)."),

(9, 3): ("faixas com elif", T(
    ("`for laudo, dias in laudos_crim:`", "desempacota cada tupla (laudo, dias na fila)"),
    ("`if dias > prazo:`", "faixa 1: passou do prazo"),
    ("`elif dias >= prazo - 2:`", "faixa 2: a dois dias ou menos do prazo"),
    ("`else:`", "faixa 3: o restante"),
) + "\n\n💡 **Conceito:** `if/elif/else` dentro de um `for` classifica **cada** registro numa faixa administrativa."),

(9, 4): ("dois dicionários com as mesmas chaves", T(
    ("`for dia in recebidas:`", "percorrer um dicionário entrega as **chaves**"),
    ("`recebidas[dia]` · `concluidas[dia]`", "a mesma chave busca o valor correspondente nos dois"),
    ("`total_c / total_r * 100`", "taxa de conclusão na semana"),
) + "\n\n💡 **Conceito:** dicionários com chaves iguais funcionam como **colunas** de uma mesma tabela."),

(9, 5): ("encontrar o maior", T(
    ("`maior_posto, maior = postos[0]`", "começa supondo que o **primeiro** é o maior"),
    ("`if qtd > maior:`", "achou um maior?"),
    ("`maior_posto, maior = posto, qtd`", "troca o campeão (duas variáveis ao mesmo tempo)"),
) + "\n\n💡 **Conceito:** o algoritmo do maior (ou do menor) guarda o melhor **até agora** e compara cada novo item."),

(9, 6): ("filtro com limite ajustável", T(
    ("`limite_km` (formulário)", "o critério vira um **parâmetro**: muda sem mexer na lógica"),
    ("`if km >= limite_km:`", "seleciona as viaturas que atingiram o limite"),
) + "\n\n💡 **Conceito:** separar o **critério** (parâmetro) da **regra** (código) é o que permite reaproveitar o programa."),

(9, 7): ("acumular só o excedente", T(
    ("`if h > jornada:`", "só os dias acima da jornada"),
    ("`extras + (h - jornada)`", "soma apenas a **diferença**, não o dia inteiro"),
    ("`sum(horas) / len(horas)`", "média com funções prontas: soma ÷ quantidade"),
) + "\n\n💡 **Conceito:** o valor acumulado pode ser um **cálculo** a partir do item, não só o item."),

(9, 8): ("laço dentro de laço", T(
    ("`for i in range(len(bens)):`", "percorre as **posições** para poder dizer \"registro 1, 2, 3\""),
    ("`for campo, valor in bens[i].items():`", "laço interno: cada campo do registro atual"),
    ('`if valor == "":`', "campo vazio = pendência de preenchimento"),
) + "\n\n💡 **Conceito:** laços aninhados percorrem **registros** e, dentro de cada um, **campos**. É uma verificação de **qualidade de dados**."),

(9, 9): ("dicionário de dicionários", T(
    ("`if unidade not in resumo:`", "primeira vez que a unidade aparece?"),
    ("`resumo[unidade] = {}`", "cria uma contagem vazia **para aquela unidade**"),
    ("`resumo[unidade][situacao] = ...get(situacao, 0) + 1`", "conta a situação **dentro** da unidade"),
) + "\n\n💡 **Conceito:** um dicionário pode guardar outros dicionários: unidade → (situação → quantidade). É uma tabela cruzada."),

(10, 0): ("os registros do caso reunidos", T(
    ("listas, tuplas e dicionários", "as mesmas estruturas dos capítulos 04 a 07, com os mesmos dados"),
    ("comentários `# IP-0062…`", "ligam cada procedimento ao seu registro de origem"),
) + "\n\n💡 **Conceito:** um conjunto único e coerente de dados (a \"fonte da verdade\") permite que todos os indicadores sejam **calculados** e não digitados."),

(10, 1): ("agrupar e filtrar procedimentos", T(
    ('`situacao = procedimento["situacao"]`', "guarda o campo numa variável para deixar o código legível"),
    ("bloco `if/else` com `contagem`", "contador por situação (capítulo 06)"),
    ("segundo `for` com `if`", "lista só os pendentes (filtro)"),
) + "\n\n💡 **Conceito:** a mesma lista de registros responde a perguntas diferentes: \"quantos em cada situação?\" e \"quais estão pendentes?\"."),

(10, 2): ("integrar com dicionário aninhado", T(
    ("os quatro blocos iniciais", "recalculam contagens e totais **a partir dos registros**"),
    ("`resumo = { setor: { categoria: valor } }`", "dicionário **aninhado**: setor → suas categorias"),
    ("`for setor, informacoes in resumo.items():`", "laço externo: cada setor"),
    ("`for categoria, quantidade in informacoes.items():`", "laço interno: cada categoria do setor"),
) + "\n\n💡 **Conceito:** integrar é **reunir** resultados de várias fontes numa estrutura só, sem redigitar números. Se um registro muda, o resumo muda junto."),

(10, 3): ("relatório de situação", T(
    ("`round(... * 100, 1)`", "indicador em percentual"),
    ('`"-" * 52`', "texto repetido: uma linha separadora"),
    ("vários `print` com rótulos", "relatório **textual**: cada indicador com o seu nome"),
    ("última linha", "deixa explícito que a conclusão é das autoridades competentes"),
) + "\n\n💡 **Conceito:** o relatório transforma **dados** em **informação** para a gestão. Decidir continua sendo humano."),

(11, 0): ("criar e chamar funções", T(
    ("`def percentual(parte, total):`", "**definição**: cria a função `percentual`; `parte` e `total` são os **parâmetros**"),
    ("corpo recuado", "o que a função faz; só executa quando ela é **chamada**"),
    ("`if total == 0: return 0.0`", "protege contra a divisão por zero; o primeiro `return` alcançado **encerra** a função"),
    ("`return round(...)`", "**devolve** o valor calculado a quem chamou e encerra a função"),
    ("`percentual(3, 4)`", "**chamada**: os **argumentos** 3 e 4 entram em `parte` e `total`, nessa ordem"),
    ("`em_minutos(7, 40) - em_minutos(6, 10)`", "a mesma função usada duas vezes: a conversão é escrita **uma única vez**"),
) + "\n\n💡 **Conceito:** função é um procedimento com **nome**, **entradas** (parâmetros) e **resultado** (`return`). `print`, `len` e `round` também são funções.\n\n⚠️ **Cuidado:** os argumentos entram **pela ordem**: `percentual(4, 3)` não dá erro, mas dá um resultado sem sentido."),

(11, 1): ("funções com repetição, decisão e reuso", T(
    ("`def contar_por(lista, campo):`", "contagem por categoria (capítulo 06) com nome: serve para **qualquer** lista e **qualquer** campo"),
    ("`return contagem`", "alinhado com o `for`: devolve só **depois** de percorrer a lista toda"),
    ("`def total_pendencias(lista):`", "acumulador (capítulo 03) dentro de uma função"),
    ("`def situacao_documental(flagrante):`", "decisão (capítulo 02): cada caminho do `if` termina num `return`"),
    ('`contar_por(laudos, "setor")`', "a **mesma** função respondendo a outra pergunta"),
) + "\n\n💡 **Conceito:** funções guardam os **padrões** já vistos (contar, somar, decidir) com um nome claro. O programa principal fica curto e legível.\n\n⚠️ **Cuidado:** o recuo do `return` decide **quando** a função termina: dentro do `for`, na primeira volta."),

(11, 2): ("testes com assert", T(
    ("`assert percentual(3, 4) == 75.0`", "caso comum: o valor é conhecido de antemão"),
    ("`assert percentual(1, 0) == 0.0`", "caso **no limite**: total zero não pode quebrar a função"),
    ('`assert contar_por([], "situacao") == {}`', "caso **vazio**: a função não pode quebrar sem registros"),
    ("`assert situacao_documental({...}) == \"completo\"`", "caso **no limite**: exatamente zero pendências"),
    ('`print("Todos os testes passaram.")`', "só é alcançado se **nenhum** `assert` falhar"),
) + "\n\n💡 **Conceito:** `assert` é o **teste de mesa** automatizado: confere a função com respostas conhecidas antes de usá-la nos dados do caso.\n\n⚠️ **Cuidado:** passar nos testes mostra que a função faz o que foi pedido nesses casos; não garante que os **dados** estejam corretos nem substitui a conferência humana."),

(11, 3): ("uma função que chama as outras", T(
    ("`def relatorio_semanal(semana, laudos, flagrantes):`", "o algoritmo inteiro com um nome; recebe a semana e os dados"),
    ('`contar_por(laudos, "situacao")`', "passo 1, reaproveitado"),
    ('`situacoes.get("concluído", 0)`', "lê a contagem sem `KeyError` se ainda não houver concluídos"),
    ("`percentual(...)` · `total_pendencias(...)`", "passos 2 e 3, reaproveitados"),
    ("função sem `return`", "aqui é de propósito: o trabalho dela é **escrever** o relatório (devolve `None`)"),
) + "\n\n💡 **Conceito:** cada passo do algoritmo vira uma função pequena e testada; a função principal só **combina** as peças."),

(11, 4): ("mesmas funções, dados novos", T(
    ('`laudos[1]["situacao"] = "concluído"`', "atualiza o registro do LAU-CRIM-08 (lista de dicionários, capítulo 07)"),
    ('`flagrantes[1]["documentos_pendentes"] = 0`', "o APF-0032/2026 recebeu os documentos"),
    ('`relatorio_semanal("02/11/2026", ...)`', "a mesma função, chamada de novo com os dados atualizados"),
) + "\n\n💡 **Conceito:** separar **funções** (o que fazer) de **dados** (sobre o quê) permite repetir o relatório toda semana sem tocar no código."),
}
