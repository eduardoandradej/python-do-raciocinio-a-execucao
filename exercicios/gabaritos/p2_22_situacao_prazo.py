# Gabarito P2-22 — Função com decisão: situação do prazo
#     python3 exercicios/gabaritos/p2_22_situacao_prazo.py

def situacao_prazo(dias_decorridos, prazo):
    if dias_decorridos <= prazo:
        return "no prazo"
    else:
        return "vencido"

print(situacao_prazo(5, 10))
print(situacao_prazo(10, 10))
print(situacao_prazo(12, 10))

assert situacao_prazo(5, 10) == "no prazo"
assert situacao_prazo(10, 10) == "no prazo"    # fronteira: o último dia ainda está no prazo
assert situacao_prazo(11, 10) == "vencido"
print("Testes ok.")
