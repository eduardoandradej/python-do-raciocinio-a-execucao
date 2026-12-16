# 🔍 Validação

[🏠 Início](README.md)

Registro do que foi **efetivamente testado** e do que **depende de conferência**. Última validação: dezembro de 2026 (Partes 1 e 2), em Linux (contêiner Ubuntu) com Python 3.13 e Git 2.43; as saídas da Parte 2 também foram conferidas com Python 3.11 e 3.12.

## ✅ Executado e conferido

### Parte 1 (módulos 00–08)

| Verificação | Como | Resultado |
|---|---|---|
| Execução de todos os scripts | `bash ambiente/testar_exemplos.sh` (12 scripts da aula + 6 gabaritos sem entrada + 4 execuções com `input()`) | 22/22 sem erro |
| Saídas documentadas = saídas reais | comparação automática entre o stdout de cada script e os blocos "Resultado esperado" dos READMEs | 15/15 idênticas |
| Alterações ao vivo sugeridas | cada alteração aplicada numa cópia e executada (`processados = 30`, `fonte` preenchida ou só com espaços, `radio_conferido`, combustível 80, `acondicionamento_informado`, `guarda_chuva`, `chovendo`, `chaves`, `pendencias` 0/5/6/8, `"15"`, limite 10) | todas conforme o texto |
| Fluxos de `gestao.py` | entradas 20/15, 20/20, 20/10, 20/21, abc, 0/0, -5/2, 12.5/3, 30/18 | conforme as tabelas do módulo 06 e dos gabaritos |
| Gabaritos 8 e 9 | `ex08_prazo.py` com 5/8/10/12; `ex09_carga_horaria.py` com abc/-3/25/40 | conforme o gabarito |
| Sequência do laboratório (módulo 02) | clone **real** do GitHub → `pwd` → `ls` → `git status` → executar → editar → executar → `git diff` → `git status` → `git restore` | idêntica à documentada |
| `ambiente/verificar_ambiente.sh` | executado | "Ambiente pronto para a aula" |
| Links e imagens relativos | script verificou todos os links `[]()`, `![]()`, `src`/`href` e as âncoras `#` de todos os `.md` | 0 quebrados |
| Recursos referenciados | todos os 41 SVGs existem, são XML válido e são usados em alguma página | 0 órfãos |
| Diagramas Mermaid | 12 blocos analisados e renderizados com a biblioteca Mermaid 11 (a mesma família usada pelo GitHub) | 0 erros |
| Legibilidade das ilustrações | SVGs renderizados em PNG sobre fundo escuro (simulando o tema escuro do GitHub) e inspecionados; cada SVG tem fundo próprio claro | legíveis; sobreposições encontradas foram corrigidas |
| Imagens no GitHub real | páginas raiz, 03 e 05 abertas nos temas claro e escuro | todas as imagens carregaram (0 quebradas) |
| Dados sensíveis | busca por senhas, tokens, chaves, CPF, telefone, e-mail; IPs | nenhum; os IPs são `10.20.x.x`, fictícios e identificados como tal |
| Codificação | todos os arquivos versionados | UTF-8, finais de linha LF |


### Parte 2 (módulos 09–13)

| Verificação | Como | Resultado |
|---|---|---|
| Execução de todos os scripts | `bash ambiente/testar_exemplos.sh`: 26 scripts dos módulos 09–13 e 20 gabaritos `p2_*`, com 12 execuções alimentadas com as entradas documentadas | todos sem erro |
| Erros de propósito | os 8 arquivos de `13-do-portugues-ao-python/erros/` **precisam falhar**; o script confere que a última linha começa com o tipo anunciado no nome do arquivo | 8/8 falham com o erro esperado |
| Saídas documentadas = saídas reais | comparação automática dos blocos "Resultado esperado" com a execução real; nos programas com `input()`, as entradas são ecoadas como aparecem no terminal | 26/26 idênticas em Python **3.11, 3.12 e 3.13** |
| Mensagens de erro citadas | a última linha de cada erro de `erros/`, do exercício P2-20 (4 erros, na ordem em que aparecem) e das tabelas de erros comuns | idênticas em 3.11, 3.12 e 3.13 |
| Alterações ao vivo sugeridas | aplicadas numa cópia e executadas: `< 5` e `<= 10`; sem atualização (repete `1`); `soma = 0` dentro do laço (dá 5); média com `0` direto; tabuada com `input()`; múltiplos de 3 (dá 6); `unidades[10]`; `append` em tupla; `Participante E` 9.8; desempacotar 2 de 3; `KeyError` sem `get` e sem `if`; `("Gestão", 2)` (dá 14 h); `7,5` com vírgula; correção do `NameError`; lista `tempos` | todas conforme o texto |
| Desafios "Qual é a saída?" e "Quantas voltas?" | executados | respostas conferem |
| Ilustrações novas | 13 SVGs gerados por script, renderizados em PNG sobre fundo escuro e inspecionados; os textos de código e o traceback desenhados conferem com os scripts | legíveis; 1 SVG inválido (`<` sem escape) e 3 desalinhamentos corrigidos |
| Links, imagens e âncoras | mesmo verificador da Parte 1, em todos os `.md` | 424 verificados, 0 quebrados; 54 SVGs válidos, 0 órfãos |

### Módulo 14 · Funções (acréscimo à Parte 2)

| Verificação | Como | Resultado |
|---|---|---|
| Execução dos scripts | `bash ambiente/testar_exemplos.sh`: 10 scripts de `14-funcoes/` e 5 gabaritos `p2_21` a `p2_25` | todos sem erro |
| Código e saída no README = arquivo e execução real | comparação automática bloco a bloco (o 09 omite no README só o comentário inicial com o algoritmo, que aparece como fluxograma) | 10/10 saídas idênticas |
| Versões do Python | mesmos scripts em **3.11, 3.12 e 3.13** | saídas idênticas nas três |
| Mensagens de erro citadas | tabela de erros comuns, exercício P2-25 (duas execuções com erro) e "Qual é a saída?" | idênticas em 3.11, 3.12 e 3.13 |
| Alterações ao vivo sugeridas | `print(a + 1)` (`TypeError` com `NoneType`); `print(total)` fora da função (`NameError`); `>` no lugar de `>=` (`AssertionError` no teste de fronteira) | conforme o texto |
| Ilustração `anatomia-da-funcao.svg` | XML válido, `<title>`/`<desc>`, fundo próprio; renderizada e conferida | legível |
| Links e âncoras | verificador em todos os `.md` (30 arquivos, 571 links) | 0 quebrados; 55 SVGs, 0 órfãos |
| Uso em sala com participantes | — | ❌ **não testado** |
| Mermaid | 18 blocos no total (6 novos) analisados e renderizados com Mermaid 11 | 0 erros |
| Dados sensíveis e codificação | mesma busca da Parte 1 nos arquivos novos | nenhum dado real; UTF-8, LF |

## 👀 Depende de conferência visual ou de uso real

- **Aparência estilizada no GitHub e Mermaid renderizado pelo próprio GitHub.** O ambiente de validação não acessava os arquivos de estilo do GitHub. A sintaxe foi validada com a biblioteca oficial, mas confira as páginas no navegador antes da aula.
- **Windows + WSL 2 real.** Os scripts usam apenas a biblioteca padrão e comandos comuns do Ubuntu (`bash`, `git`, `python3`, `nano`). Não foram executados numa máquina Windows com WSL.
- **Mensagens do Git em português.** Os resultados esperados mostram as mensagens em inglês; com o Ubuntu configurado em português, o texto muda.
- **Formato dos tracebacks.** O desenho dos `^`/`~` e o caminho do arquivo variam com a versão do Python e a pasta do clone; por isso o módulo 13 mostra a saída completa como **exemplo** e só compara a **última linha**. Python 3.10 não estava disponível no ambiente de validação.
- **Projeção em sala.** O tamanho das ilustrações foi pensado para projeção (largura de 960 a 1200 px), mas convém testar no projetor ou no compartilhamento de tela que será usado.

## Como repetir

```bash
bash ambiente/verificar_ambiente.sh
bash ambiente/testar_exemplos.sh
```

## Laboratório virtual (Colab · Caso Lago Feio)

| Verificação | Resultado |
|---|---|
| 13 notebooks executados em kernel limpo, com gabarito e com parâmetros extremos | ✅ detalhes em [colab/VALIDACAO.md](colab/VALIDACAO.md) |
| Links dos 15 módulos, das páginas das partes e desta página para os capítulos | ✅ verificados |
| História trocada para o Caso Lago Feio (ficcional): nenhuma menção ao caso anterior em notebooks, páginas, módulos e SVGs; saídas e gabaritos regenerados e conferidos | ✅ |
| Execução no Google Colab real | ❌ **não testada** |

## Manual de apoio (PDF)

| Verificação | Resultado |
|---|---|
| Passos conferidos com o texto das páginas oficiais (VS Code, Git, Python, GitHub Docs, GitLab Docs, Claude Code) em 15/12/2026 | ✅ |
| Telas oficiais baixadas das próprias páginas, com licença conferida (VS Code docs: CC BY 3.0 US; GitHub Docs: CC BY 4.0) | ✅ |
| PDF gerado (A4, 29 páginas); cada página renderizada e conferida: nenhuma figura cortada entre páginas | ✅ |
| Diagramas SVG gerados por script e válidos como XML | ✅ |
| Instalações, criação de conta, autenticação e extensão Claude Code executadas num Windows real | ❌ **não testado** |
