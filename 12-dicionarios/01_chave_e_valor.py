# Módulo 12 — Dicionário: chave e valor
#     python3 12-dicionarios/01_chave_e_valor.py
#
# Um dicionário guarda pares CHAVE: VALOR entre chaves { }.
# Em vez de posições (0, 1, 2...), buscamos pelo NOME do campo.
# Registro fictício.

registro = {
    "protocolo": "PR-0042",
    "unidade": "Alfa",
    "pendencias": 3,
}

print(registro)
print(registro["unidade"])                 # ler pela chave

# Alterar um valor existente e incluir uma chave nova: mesma escrita
registro["pendencias"] = 2                 # altera
registro["responsavel"] = "Servidor B"     # inclui
print(registro)

# A chave existe?  ->  in
print("situacao" in registro)              # False
print("unidade" in registro)               # True

# Ler uma chave que não existe com [ ] gera KeyError.
# get() devolve um valor padrão em vez de erro:
print(registro.get("situacao", "não informada"))
