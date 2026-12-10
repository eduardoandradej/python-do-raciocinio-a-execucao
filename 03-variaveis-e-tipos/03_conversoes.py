# Módulo 03 — Conversões de tipos
# int(), float() e str() transformam um valor em outro tipo.

texto_quantidade = "15"            # chegou como texto (por exemplo, digitado ou lido de um arquivo)
quantidade = int(texto_quantidade) # agora é número inteiro
print(quantidade + 5)

texto_distancia = "12.5"
distancia = float(texto_distancia)
print(distancia * 2)

total = 20
mensagem = "Total de registros: " + str(total)   # número -> texto para juntar com texto
print(mensagem)

# Por que protocolos e matrículas costumam ser TEXTO?
protocolo = "000457"               # os zeros à esquerda fazem parte do identificador
print("Protocolo como texto:", protocolo)
print("Protocolo como número:", int(protocolo))   # os zeros se perdem!

# Não faz sentido somar protocolos: eles identificam, não medem.
