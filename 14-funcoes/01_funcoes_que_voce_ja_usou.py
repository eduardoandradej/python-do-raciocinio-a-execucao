# Funções que você já usou: cada uma recebe valores entre parênteses e devolve (ou mostra) um resultado.
#     python3 14-funcoes/01_funcoes_que_voce_ja_usou.py

tempos = [42, 35, 58, 27]

print(len(tempos))           # len recebe a lista e devolve quantos itens há
print(max(tempos))           # max devolve o maior valor
print(round(3.14159, 2))     # round recebe DOIS valores: o número e as casas decimais
print(int("12") + 1)         # int recebe um texto e devolve um número

quantidade = len(tempos)     # o valor devolvido pode ser guardado numa variável
print("Atendimentos:", quantidade)
