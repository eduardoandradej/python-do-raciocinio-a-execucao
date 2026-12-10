# 🔍 Validação

[🏠 Início](README.md)

Registro do que foi **efetivamente testado** e do que **depende de conferência**. Última validação: dezembro de 2026, em Linux (contêiner Ubuntu) com Python 3.13 e Git 2.43.

## ✅ Executado e conferido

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
| Tempo | soma dos módulos 00–07: 3 + 9 + 8 + 15 + 10 + 20 + 15 + 10 | 90 min (estimativa) |

## 👀 Depende de conferência visual ou de uso real

- **Aparência estilizada no GitHub e Mermaid renderizado pelo próprio GitHub.** O ambiente de validação não acessava os arquivos de estilo do GitHub. A sintaxe foi validada com a biblioteca oficial, mas confira as páginas no navegador antes da aula.
- **Windows + WSL 2 real.** Os scripts usam apenas a biblioteca padrão e comandos comuns do Ubuntu (`bash`, `git`, `python3`, `nano`). Não foram executados numa máquina Windows com WSL.
- **Mensagens do Git em português.** Os resultados esperados mostram as mensagens em inglês; com o Ubuntu configurado em português, o texto muda.
- **Duração real de 90 minutos.** É uma estimativa; recomenda-se um ensaio cronometrado (veja a [rota reduzida](instrutor/ROTEIRO_90_MINUTOS.md#-rota-reduzida-atraso-de-15-minutos-ou-mais)).
- **Projeção em sala.** O tamanho das ilustrações foi pensado para projeção (largura de 960 a 1200 px), mas convém testar no projetor ou no compartilhamento de tela que será usado.

## Como repetir

```bash
bash ambiente/verificar_ambiente.sh
bash ambiente/testar_exemplos.sh
```
