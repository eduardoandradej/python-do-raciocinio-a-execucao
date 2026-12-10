#!/usr/bin/env bash
# Executa todos os exemplos da aula, inclusive os que pedem entrada (input).
# Uso (a partir da raiz do repositório):  bash ambiente/testar_exemplos.sh
set -u
falhas=0

rodar() {   # rodar <arquivo> [entrada]
    if printf '%b' "${2:-}" | python3 "$1" >/dev/null 2>&1; then
        echo "[OK]    $1 ${3:-}"
    else
        echo "[ERRO]  $1 ${3:-}"
        falhas=$((falhas + 1))
    fi
}

for arquivo in 02-*/*.py 03-*/*.py 04-*/*.py 05-*/*.py \
               06-aplicacoes-praticas/inteligencia.py \
               06-aplicacoes-praticas/operacional.py \
               06-aplicacoes-praticas/pericia.py \
               exercicios/gabaritos/ex0[1-8]*.py; do
    rodar "$arquivo"
done

rodar 06-aplicacoes-praticas/gestao.py '20\n15\n' '(entradas 20 e 15)'
rodar 06-aplicacoes-praticas/gestao.py '20\n21\n' '(entradas 20 e 21)'
rodar 06-aplicacoes-praticas/gestao.py 'abc\n'    '(entrada abc)'
rodar exercicios/gabaritos/ex09_carga_horaria.py '25\n' '(entrada 25)'

if [ "$falhas" -eq 0 ]; then
    echo "== Todos os exemplos executaram sem erro =="
else
    echo "== $falhas exemplo(s) com erro =="
fi
exit "$falhas"
