# Gera a versão "comentada linha a linha" de um código da trilha.
# O comentário vem na linha ACIMA de cada instrução, em português, com o mesmo recuo.
# O código principal continua limpo; esta versão aparece só no bloco recolhido "💬 Código comentado".
import re

def _sem_comentario(l):
    if "#@param" in l:
        return l.split("#@param")[0].rstrip(), True
    # remove comentário final (fora de aspas)
    dentro, q = False, None
    for i, ch in enumerate(l):
        if ch in "\"'":
            if not dentro:
                dentro, q = True, ch
            elif ch == q:
                dentro = False
        elif ch == "#" and not dentro:
            return l[:i].rstrip(), False
    return l.rstrip(), False

def _explicar(s, form):
    m = re.match(r"^(\w+) = (.+)$", s)
    if m and not s.startswith(("if ", "for ", "while ")):
        nome, v = m.groups()
        sufixo = " (o valor vem do formulário do Colab)" if form else ""
        if re.fullmatch(r"\d+", v):
            if v == "0":
                papel = PAPEIS.get(nome, "um contador ou acumulador")
                return f"{nome} começa em 0, antes do laço: será {papel}"
            return f"guarda o número {v} na variável {nome}" + sufixo
        m2 = re.fullmatch(r'(\w+)\[(".+")\]', v)
        if m2:
            return f"lê o campo {m2.group(2)} do registro {m2.group(1)} e guarda em {nome}"
        if re.fullmatch(r"\w+ \+ \[.+\]", v):
            return f"junta {v.split(' +')[0]} com mais registros, formando a nova lista {nome}"
        if re.fullmatch(r'".*"', v):
            return f"guarda um texto (str) na variável {nome}" + sufixo
        if v in ("True", "False"):
            return f"guarda o valor lógico {v} (bool) em {nome}" + sufixo
        if v == "[]":
            return f"cria a lista vazia {nome}"
        if v == "{}":
            return f"cria o dicionário vazio {nome}"
        if v == "[":
            return f"começa a lista {nome}: {PROXIMA.get(nome, 'os itens')} vêm nas linhas abaixo, até o ]"
        if v == "{":
            return f"começa o dicionário {nome}: um par chave: valor por linha, até o }}"
        if v.startswith("[") and "(" in v:
            return f"cria {nome}: uma lista de tuplas (um registro fixo em cada tupla)"
        if v.startswith("[") and "{" in v:
            return f"cria {nome}: uma lista de dicionários (um registro com campos em cada dicionário)"
        if v.startswith("[["):
            return f"cria {nome}: uma lista de listas (cada lista interna é uma linha)"
        if v.startswith("["):
            return f"cria a lista {nome} com os valores entre colchetes"
        if v.startswith("{") and "[" in v:
            return f"cria {nome}: um dicionário de listas (cada chave guarda uma coluna)"
        if v.startswith("{"):
            return f"cria o dicionário {nome}: cada chave aponta para um valor"
        if re.fullmatch(rf"{nome} \+ 1", v):
            return f"contador: soma 1 a {nome}"
        if v.startswith(f"{nome} + "):
            return f"acumulador: soma {v[len(nome) + 3:]} ao valor atual de {nome}"
        if ".get(" in v and v.endswith("+ 1"):
            return f"conta mais um: get devolve o valor atual (ou 0, se ainda não existe) e soma 1"
        if v.startswith("round("):
            return f"calcula e arredonda; o resultado vai para {nome}"
        if v.startswith(nome + " -"):
            return f"subtrai do valor atual de {nome}"
        return f"calcula {v} e guarda o resultado em {nome}"
    m = re.match(r"^(\w+\[.*\]) = (.+)$", s)
    if m and " == " not in s:
        alvo, v = m.groups()
        mi = re.fullmatch(r"(\w+)\[(\d+)\]", alvo)
        if mi and not v.endswith("+ 1"):
            return f"altera o item da posição {mi.group(2)} de {mi.group(1)} (listas podem mudar)"
        if ".get(" in v and v.endswith("+ 1"):
            return f"conta mais um em {alvo}: get devolve o valor atual (ou 0) e soma 1"
        if ".get(" in v:
            return f"soma ao valor atual de {alvo} (get devolve 0 se a chave ainda não existe)"
        if v == "1":
            return f"primeira ocorrência: cria a chave com o valor 1"
        if v == "{}":
            return f"cria um dicionário vazio dentro de {alvo.split('[')[0]}"
        return f"altera (ou cria) o item {alvo}"
    m = re.match(r"^([\w\[\]\"\-]+) \+= 1$", s)
    if m:
        return f"contador: soma 1 a {m.group(1)}"
    m = re.match(r"^([\w\[\]\"\-]+) \+= (.+)$", s)
    if m:
        return f"acumulador: soma {m.group(2)} a {m.group(1)}"
    m = re.match(r"^([\w\[\]\"\-]+) -= (.+)$", s)
    if m:
        return f"subtrai {m.group(2)} de {m.group(1)}"
    m = re.match(r"^((?:\w+, )+\w+) = (.+)$", s)
    if m:
        nomes, v = m.groups()
        if re.fullmatch(r"(0, )+0", v):
            return f"os acumuladores {nomes} começam em 0, antes do laço"
        if re.fullmatch(r"(\[\], )+\[\]", v):
            return f"cria de uma vez as listas vazias {nomes}"
        if re.fullmatch(r"\w+\[0\]", v):
            return f"desempacota o primeiro registro em {nomes}: começa supondo que ele é o maior"
        return f"atualiza ao mesmo tempo {nomes}"
    m = re.match(r"^for (.+) in range\((.+)\):$", s)
    if m:
        return f"repete para cada número de range({m.group(2)}); a cada volta, {m.group(1)} recebe o próximo"
    m = re.match(r"^for (.+) in (.+)\.items\(\):$", s)
    if m:
        return f"percorre os pares (chave, valor) de {m.group(2)}; cada par é desempacotado em {m.group(1)}"
    m = re.match(r"^for (.+) in (.+)\.values\(\):$", s)
    if m:
        return f"percorre só os valores de {m.group(2)}; cada um vai para {m.group(1)}"
    m = re.match(r"^for (\w+(?:, \w+)+) in (.+):$", s)
    if m:
        return f"repete para cada registro de {m.group(2)}, desempacotando os campos em {m.group(1)}"
    m = re.match(r"^for (\w+) in (.+):$", s)
    if m:
        return f"repete para cada item de {m.group(2)}; a cada volta, o item atual se chama {m.group(1)}"
    m = re.match(r"^while (.+):$", s)
    if m:
        return f"repete enquanto {m.group(1)} for verdadeiro"
    m = re.match(r"^if (.+):$", s)
    if m:
        return f"testa: {m.group(1)}? Se for True, executa o bloco recuado abaixo"
    m = re.match(r"^elif (.+):$", s)
    if m:
        return f"senão, testa: {m.group(1)}?"
    if s == "else:":
        return "senão: nenhum teste anterior foi verdadeiro"
    m = re.match(r"^(\w+)\.append\((.+)\)$", s)
    if m:
        return f"inclui {m.group(2)} no fim da lista {m.group(1)}"
    m = re.match(r"^def (\w+)\((.*)\):$", s)
    if m:
        ps = m.group(2)
        if not ps:
            return f"cria a função {m.group(1)}, sem parâmetros; o corpo recuado só executa quando ela for chamada"
        if "," in ps:
            return f"cria a função {m.group(1)}; os parâmetros {ps} recebem os valores da chamada, na ordem; o corpo recuado só executa quando ela for chamada"
        return f"cria a função {m.group(1)}; o parâmetro {ps} recebe o valor da chamada; o corpo recuado só executa quando ela for chamada"
    m = re.match(r"^return (.+)$", s)
    if m:
        return f"devolve {m.group(1)} a quem chamou a função e encerra a função"
    m = re.match(r"^assert (.+)$", s)
    if m:
        return f"teste: se {m.group(1)} for falso, o programa para com AssertionError"
    if s.startswith("print(") and s.endswith(")"):
        return _print(s[6:-1])
    return None

def _args(t):
    partes, nivel, q, atual = [], 0, None, ""
    for ch in t:
        if q:
            atual += ch
            if ch == q:
                q = None
            continue
        if ch in "\"'":
            q = ch
        elif ch in "([{":
            nivel += 1
        elif ch in ")]}":
            nivel -= 1
        if ch == "," and nivel == 0:
            partes.append(atual.strip()); atual = ""
        else:
            atual += ch
    if atual.strip():
        partes.append(atual.strip())
    return partes

def _descrever(o):
    m = re.fullmatch(r'(\w+)\[("[^"]+")\]', o)
    if m: return f"o campo {m.group(2)} de {m.group(1)}"
    m = re.fullmatch(r"type\((\w+)\)\.__name__", o)
    if m: return f"o nome do tipo de {m.group(1)}"
    if re.fullmatch(r"\w+(\[[^\]]+\]){2,}", o): return f"o item {o} (primeiro escolhe o registro, depois a posição ou o campo)"
    if re.search(r" (==|!=|<=|>=|<|>|in|and|or) ", o) or o.startswith("not "): return f"o resultado (True ou False) de {o}"
    if re.search(r"[-+*/%]", o): return f"o resultado da conta {o}"
    return f"o resultado de {o}"

def _print(t):
    a = _args(t)
    if len(a) == 1:
        x = a[0]
        m = re.fullmatch(r"type\((.+)\)", x)
        if m: return f"mostra o tipo do valor guardado em {m.group(1)}"
        m = re.fullmatch(r"(\w+)\.(keys|values|items)\(\)", x)
        if m: return {"keys": f"mostra só as chaves de {m.group(1)}", "values": f"mostra só os valores de {m.group(1)}", "items": f"mostra os pares (chave, valor) de {m.group(1)}"}[m.group(2)]
        m = re.fullmatch(r"(\w+)\[(-?\d+)\]", x)
        if m: return f"mostra o item da posição {m.group(2)} de {m.group(1)}"
        m = re.fullmatch(r'(\w+)\[(".+")\]', x)
        if m: return f"mostra o valor da chave {m.group(2)} em {m.group(1)}"
        if re.fullmatch(r'"[^"]*" \* \d+', x): return "mostra uma linha separadora (o texto repetido várias vezes)"
        if x.startswith('f"'): return "mostra um texto formatado: o que está entre { } é trocado pelo valor"
        if re.fullmatch(r'"[^"]*"', x): return "mostra um texto fixo"
        if re.fullmatch(r"\w+", x): return f"mostra o valor de {x}"
    textos = [x for x in a if re.fullmatch(r'"[^"]*"', x)]
    nomes = [x for x in a if re.fullmatch(r"\w+", x)]
    outros = [x for x in a if x not in textos and x not in nomes]
    partes = []
    if textos: partes.append("o texto entre aspas")
    if nomes: partes.append("o valor de " + ", ".join(nomes))
    for o in outros:
        m = re.fullmatch(r"len\((\w+)\)", o)
        if m: partes.append(f"quantos itens {m.group(1)} tem")
        elif o.startswith('f"'): partes.append("um texto formatado")
        else: partes.append(_descrever(o))
    if len(partes) > 1:
        return "mostra na tela " + "; ".join(partes[:-1]) + " e " + partes[-1]
    return "mostra na tela " + partes[0]

PAPEIS, PROXIMA = {}, {}

def _analisar(codigo):
    PAPEIS.clear(); PROXIMA.clear()
    linhas = codigo.split("\n")
    for l in linhas:
        t = l.strip()
        m = re.match(r"^(\w+) (?:\+= 1|= \1 \+ 1)$", t)
        if m: PAPEIS[m.group(1)] = "um contador (soma 1 a cada caso)"
        m = re.match(r"^(\w+) (?:\+= |= \1 \+ )(.+)$", t)
        if m and m.group(2) != "1": PAPEIS.setdefault(m.group(1), "um acumulador (soma valores)")
    for k, l in enumerate(linhas[:-1]):
        m = re.match(r"^(\w+) = \[$", l.strip())
        if m:
            prox = linhas[k + 1].strip()
            PROXIMA[m.group(1)] = "as tuplas (um registro fixo por tupla)" if prox.startswith("(") else ("os dicionários (um registro com campos em cada um)" if prox.startswith("{") else "os itens")

def comentar(codigo):
    _analisar(codigo)
    saida, literal = [], 0
    for linha in codigo.split("\n"):
        limpa, form = _sem_comentario(linha)
        s = limpa.strip()
        recuo = limpa[: len(limpa) - len(limpa.lstrip())]
        if not s:
            saida.append("")
            continue
        if literal > 0:                       # dentro de uma lista/dicionário de várias linhas
            saida.append(limpa)
            literal += s.count("[") + s.count("{") - s.count("]") - s.count("}")
            continue
        texto = _explicar(s, form)
        if texto:
            saida.append(f"{recuo}# {texto}")
        saida.append(limpa)
        literal += s.count("[") + s.count("{") - s.count("]") - s.count("}")
    return "\n".join(saida)
