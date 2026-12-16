# Criar uma função com def e chamá-la quantas vezes for preciso.
#     python3 14-funcoes/02_criar_e_chamar.py

def media(nota1, nota2):          # def: cria a função; nota1 e nota2 são os PARÂMETROS
    resultado = (nota1 + nota2) / 2
    return resultado              # return: devolve o valor para quem chamou

# Até aqui nada foi calculado: def só ENSINA o Python a fazer.
print("Função criada.")

print(media(7, 9))                # chamada: 7 e 9 são os ARGUMENTOS
print(media(6, 6.5))
m = media(10, 5)                  # o valor devolvido pode ser guardado
print("Média guardada:", m)
