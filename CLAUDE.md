# Diretrizes para manutenção (agentes e colaboradores)

Repositório educacional **Python — Do Raciocínio à Execução**: material introdutório em duas partes: Parte 1 (módulos 00–08, do raciocínio ao primeiro programa) e Parte 2 (módulos 09–14, repetição, estruturas de dados e funções) para profissionais da Segurança Pública (MBA FGV/SEPOL). Material **complementar, independente e não oficial**. Idioma: **português do Brasil**.

**Diretriz central:** o GitHub é a sala de aula; o terminal é o laboratório.

## Princípios

- Público adulto, experiente na própria área e iniciante em programação: **não infantilizar**.
- Progressão: mundo real → pensamento computacional → representação lógica → código → execução → resultado.
- Em cada demonstração: contexto, ilustração ou fluxograma, código, comando exato, resultado esperado, pergunta, alteração ao vivo e explicação.
- Ciclo **Prever → Executar → Observar → Explicar → Modificar**.

## Regras técnicas

- Python 3 (3.10 ou superior recomendado), **somente biblioteca padrão**, UTF-8, sem classes, decorators ou frameworks no percurso principal.
- Comandos documentados sempre **a partir da raiz** do repositório (`python3 05-logica-e-condicionais/01_saindo_de_casa.py`).
- Toda saída mostrada em README deve ser **idêntica** à execução real. Ao alterar um script, atualize o README correspondente. O módulo 06 incorpora o código completo dos programas.
- Ilustrações em `assets/` como **SVG local**, com `<title>`/`<desc>` e fundo próprio (legível nos temas claro e escuro). Links e imagens **relativos**. Mermaid compatível com GitHub.
- `assets/diagramas/NN-*.svg` são os cartões-síntese originais do material base: preserve-os e use-os como "Resumo em uma tela".
- Cada módulo tem navegação 🏠 início · ← anterior · próximo →.
- O repositório é voltado aos participantes: **não mostra tempo** nem menciona instrutor ou material de mediação.
- Parte 2: cada estrutura aparece **lado a lado** em português estruturado e Python (avise que a notação pode diferir da usada em aula). Programas com `input()` mostram no README as entradas digitadas, e `ambiente/testar_exemplos.sh` os executa com essas entradas.
- `13-do-portugues-ao-python/erros/` contém **erros de propósito**: esses arquivos devem continuar falhando com o tipo indicado no nome. Não os "corrija".
- Exercícios: Parte 1 em `exercicios/README.md`, Parte 2 em `exercicios/PARTE_2.md`; gabaritos executáveis em `exercicios/gabaritos/`.
- `colab/` é o laboratório virtual (Caso Lago Feio, capítulos 00–11, uma só história ligada aos módulos). Notebooks e páginas são **gerados** por `colab/ferramentas/` (`gerar_notebooks.py`, `gerar_paginas.py`): edite os geradores, não os `.ipynb`. Valide com `validar_notebooks.py --respostas`.
- `manual/` é o manual de apoio em PDF (VS Code, Git, GitHub, Claude Code). Edite `manual/fonte/manual.html` e os geradores; regenere com `python3 manual/fonte/diagramas.py` e `node manual/fonte/gerar_pdf.js`. Telas oficiais em `manual/fonte/img/` mantêm a atribuição de licença.

## Limites de conteúdo

- **Somente dados fictícios.** Nenhum dado pessoal ou institucional real, nenhuma credencial.
- Exemplos limitados a **organização, conferência, cálculo e validação administrativa**. Nunca automatizar decisões de abordagem policial, suspeição, culpabilidade, uso da força, diagnóstico ou conclusão pericial.
- Não ensinar Docker, Kubernetes ou administração Linux ou Git além do necessário.

## Antes de concluir uma alteração

```bash
bash ambiente/testar_exemplos.sh
```

Confira os links relativos e as imagens, e declare em [VALIDACAO.md](VALIDACAO.md) o que foi e o que **não** foi testado. Não publique remotamente sem autorização.
