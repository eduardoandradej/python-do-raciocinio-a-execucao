# print não é return: print MOSTRA na tela; return DEVOLVE o valor para o programa.
#     python3 14-funcoes/07_print_nao_e_return.py

def dobro_mostra(x):
    print(x * 2)          # mostra, mas não devolve nada

def dobro_devolve(x):
    return x * 2          # devolve; quem chamou decide o que fazer

a = dobro_mostra(5)       # aparece 10 na tela...
print("a =", a)           # ...mas a guardou None ("nada")

b = dobro_devolve(5)      # nada aparece na tela...
print("b =", b)           # ...e b guardou 10
print("b + 1 =", b + 1)   # com o valor devolvido dá para continuar calculando
