#!/usr/bin/env bash
# Verifica se o ambiente tem o necessário para a aula.
# Uso (a partir da raiz do repositório):  bash ambiente/verificar_ambiente.sh
set -u

ok=0
checar() {
    if command -v "$1" >/dev/null 2>&1; then
        echo "[OK]    $1 encontrado: $($1 --version 2>&1 | head -n 1)"
    else
        echo "[FALTA] $1 não encontrado. Instale com: sudo apt install -y $2"
        ok=1
    fi
}

echo "== Verificando o ambiente da aula =="
if grep -qi microsoft /proc/version 2>/dev/null; then
    echo "[OK]    executando dentro do WSL"
else
    echo "[INFO]  não parece ser WSL (tudo bem se for um Linux nativo)"
fi

checar python3 python3
checar git git
checar nano nano

if command -v python3 >/dev/null 2>&1; then
    if python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)'; then
        echo "[OK]    Python 3.10 ou superior"
    else
        echo "[AVISO] Python abaixo de 3.10: os exemplos devem funcionar, mas recomenda-se atualizar"
    fi
fi

if [ -f 02-ambiente-de-execucao/primeiro_programa.py ]; then
    echo "== Executando o primeiro programa =="
    python3 02-ambiente-de-execucao/primeiro_programa.py || ok=1
else
    echo "[AVISO] execute este script a partir da raiz do repositório"
    ok=1
fi

if [ "$ok" -eq 0 ]; then
    echo "== Ambiente pronto para a aula =="
else
    echo "== Há itens a corrigir (veja acima) =="
fi
exit "$ok"
