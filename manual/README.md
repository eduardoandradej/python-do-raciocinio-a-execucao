# Manual de apoio ao desenvolvimento de códigos com IA

**Edição 2.0 · fundamentos para quem está começando**

**[📄 Abrir o manual em PDF](Manual_de_Apoio_Desenvolvimento_com_IA.pdf)** (29 páginas, A4)

O manual reúne a base que costuma faltar a quem começa a programar:

- o que é o VS Code, o Git, o Git Bash, o GitHub e o GitLab;
- o que são versionamento e branches;
- como instalar e configurar o VS Code, o Git e o Python;
- como criar uma conta no GitHub e proteger o acesso;
- como criar um repositório público ou privado, e como mudar isso depois;
- como clonar o repositório no VS Code;
- como instalar o Claude Code;
- um prompt básico para criar a estrutura do repositório;
- commit, push, pull e pull request;
- como fazer o Claude salvar e atualizar o código, com limites e permissões.

Os passos foram conferidos nos sites oficiais em 15/12/2026. As telas reais vêm da documentação pública do VS Code (CC BY 3.0 US) e do GitHub Docs (CC BY 4.0). Estão inteiras, sem cortes, e as marcações numeradas foram acrescentadas neste manual. Os diagramas são autorais.

> Material complementar, independente e não oficial. Use somente dados fictícios.

## Como regenerar o PDF

A partir da raiz do repositório (requer Python 3 e Node com Playwright):

```bash
python3 manual/fonte/diagramas.py
```

```bash
node manual/fonte/gerar_pdf.js
```

| Arquivo | Conteúdo |
|---|---|
| `fonte/manual.html` | texto do manual |
| `fonte/estilo.css` | diagramação (A4, texto preto, uma cor de destaque) |
| `fonte/diagramas.py` | gera os diagramas SVG em `fonte/diagramas/` |
| `fonte/img/` | telas oficiais (créditos no capítulo 19 do manual) |
| `fonte/gerar_pdf.js` | gera o PDF com Chromium |

Quando uma ferramenta mudar a interface, confira a página oficial (links no capítulo 19), atualize `manual.html` e gere o PDF de novo.
