# Módulo 05 — Situações 3 e 4: decisões na rotina administrativa
#     python3 05-logica-e-condicionais/03_condicionais.py
# Dados fictícios. O programa organiza a conferência;
# a decisão final é sempre de um profissional responsável.

# --- Situação 3: conferência documental ---
registro_completo = True
material_identificado = False

if registro_completo and material_identificado:
    print("Checklist documental completo.")
else:
    print("Necessária conferência humana.")

# --- Situação 4: múltiplas condições (if / elif / else) ---
pendencias = 8      # contagem fictícia, nunca negativa

if pendencias == 0:
    print("Nenhuma pendência.")
elif pendencias <= 5:
    print("Até cinco pendências.")
else:
    print("Mais de cinco pendências.")

# O Python testa de cima para baixo e executa APENAS o primeiro bloco verdadeiro.
# Experimente: pendencias = 0, depois 5, depois 6.
