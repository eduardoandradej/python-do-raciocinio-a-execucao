#!/usr/bin/env bash
# Executa todos os exemplos da aula (Partes 1 e 2), inclusive os que pedem entrada (input),
# e confere que os erros de propósito de 13-do-portugues-ao-python/erros/ falham como anunciado.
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

# ---------- Parte 2 ----------
com_entrada="09-repeticao/05_repetir_ate_zero.py 09-repeticao/06_contador_e_acumulador.py \
10-listas/06_ler_tres_numeros.py 13-do-portugues-ao-python/01_media_duas_notas.py \
13-do-portugues-ao-python/02_tipos_e_input.py exercicios/gabaritos/p2_04_somar_ate_zero.py \
exercicios/gabaritos/p2_05_media_sentinela.py exercicios/gabaritos/p2_06_tabuada.py \
exercicios/gabaritos/p2_12_ler_para_lista.py exercicios/gabaritos/p2_19_traducao.py"

for arquivo in 09-*/*.py 10-*/*.py 11-*/*.py 12-*/*.py 13-*/*.py 14-*/*.py exercicios/gabaritos/p2_*.py; do
    case " $com_entrada " in *" $arquivo "*) continue ;; esac
    rodar "$arquivo"
done

rodar 09-repeticao/05_repetir_ate_zero.py '12\n8\n20\n0\n' '(entradas 12, 8, 20, 0)'
rodar 09-repeticao/06_contador_e_acumulador.py '15\n30\n20\n0\n' '(entradas 15, 30, 20, 0)'
rodar 09-repeticao/06_contador_e_acumulador.py '0\n' '(entrada 0)'
rodar 10-listas/06_ler_tres_numeros.py '4\n10\n7\n' '(entradas 4, 10, 7)'
rodar 13-do-portugues-ao-python/01_media_duas_notas.py '7.5\n8\n' '(entradas 7.5 e 8)'
rodar 13-do-portugues-ao-python/01_media_duas_notas.py '6\n6.5\n' '(entradas 6 e 6.5)'
rodar 13-do-portugues-ao-python/02_tipos_e_input.py '21\n' '(entrada 21)'
rodar exercicios/gabaritos/p2_04_somar_ate_zero.py '5\n10\n0\n' '(entradas 5, 10, 0)'
rodar exercicios/gabaritos/p2_05_media_sentinela.py '8\n0\n9.5\n-1\n' '(entradas 8, 0, 9.5, -1)'
rodar exercicios/gabaritos/p2_06_tabuada.py '9\n' '(entrada 9)'
rodar exercicios/gabaritos/p2_12_ler_para_lista.py '3\n4\n9\n2\n' '(entradas 3; 4, 9, 2)'
rodar exercicios/gabaritos/p2_19_traducao.py '4\n8\n6\n10\n0\n' '(entradas 4, 8, 6, 10, 0)'

# Os arquivos de erros/ DEVEM falhar, e com o tipo de erro anunciado no nome.
for arquivo in 13-do-portugues-ao-python/erros/*.py; do
    nome=$(basename "$arquivo" .py)
    case "$nome" in
        *_nameerror) esperado=NameError ;;
        *_syntaxerror) esperado=SyntaxError ;;
        *_indentationerror) esperado=IndentationError ;;
        *_typeerror) esperado=TypeError ;;
        *_valueerror) esperado=ValueError ;;
        *_indexerror) esperado=IndexError ;;
        *_keyerror) esperado=KeyError ;;
        *_zerodivisionerror) esperado=ZeroDivisionError ;;
        *) esperado="?" ;;
    esac
    ultima=$(python3 "$arquivo" 2>&1 </dev/null | tail -n 1)
    case "$ultima" in
        "$esperado:"*) echo "[OK]    $arquivo (falhou como esperado: $esperado)" ;;
        *) echo "[ERRO]  $arquivo (esperava $esperado; obteve: $ultima)"; falhas=$((falhas + 1)) ;;
    esac
done

if [ "$falhas" -eq 0 ]; then
    echo "== Todos os exemplos executaram sem erro =="
else
    echo "== $falhas exemplo(s) com erro =="
fi
exit "$falhas"
