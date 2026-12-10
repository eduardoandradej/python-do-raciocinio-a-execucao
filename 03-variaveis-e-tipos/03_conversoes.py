# Módulo 03 — Conversões de tipos
# int(), float() e str() criam um valor de outro tipo a partir do original.
#     python3 03-variaveis-e-tipos/03_conversoes.py

texto = "10"                  # chegou como texto (digitado ou lido de um arquivo)
print(int(texto) + 10)        # int("10") -> 10; então 10 + 10 = 20
print(str(10) + texto)        # str(10) -> "10"; então "10" + "10" = "1010"
print(float("12.5") * 2)      # float("12.5") -> 12.5; então 25.0

# Armadilha: bool() de um texto NÃO interpreta "sim" ou "não".
print(bool("False"))          # True! Qualquer texto não vazio vale True.

# Por que protocolos e matrículas costumam ser TEXTO?
protocolo = "0012"            # os zeros à esquerda fazem parte do identificador
print(protocolo)              # 0012
print(int(protocolo))         # 12 -> os zeros se perderam!
# Identificadores identificam; não servem para somar ou calcular médias.
