<div align="center">

[🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · [← 00 Boas-vindas](../00-boas-vindas/README.md) · **01 Universo computacional** · [02 Ambiente de execução →](../02-ambiente-de-execucao/README.md) · [🕵️ Colab: cap. 00](../colab/README.md#capítulo-00--a-história-começa)

`🟨🟨⬜⬜⬜⬜⬜⬜ módulo 01 de 08`

</div>

# 01 · O universo computacional

> **Objetivo:** enxergar onde a programação está inserida, do hardware à nuvem, sem decorar nada.
> **Mundo real → camadas → serviços → nuvem → Python.**

Ao abrir um sistema no trabalho, você vê uma tela. Por trás dela há camadas, máquinas, redes e serviços. Vamos descer até o hardware e subir de volta até a nuvem.

---

## 1️⃣ Do clique ao processador: as camadas

![Camadas do computador: usuário, aplicações, sistema operacional, kernel e hardware](../assets/diagramas/camadas-computador.svg)

| Camada | Papel | Analogia no trabalho |
|---|---|---|
| **Usuário** | quem pede e interpreta | o profissional |
| **Aplicações** | resolvem tarefas (navegador, planilha, **Python**) | os formulários e sistemas |
| **Sistema operacional** | administra arquivos, programas, usuários | a administração do prédio |
| **Kernel** | núcleo do SO, fala com o hardware | a central de manutenção |
| **Hardware** | a parte física | o prédio, os móveis, os cabos |

> 🔑 **Hardware** é o que se toca. **Sistema operacional** é o intermediário que organiza o uso do hardware. **Aplicação** é o programa que resolve um problema seu. O kernel é **parte** do sistema operacional, não um sistema separado.

### O hardware como um setor de trabalho

![Processador, RAM, armazenamento e rede com analogias](../assets/ilustracoes/hardware-componentes.svg)

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Onde o código vive](../assets/diagramas/01-camadas.svg)

</details>

---

## 2️⃣ Sistemas operacionais: um para cada necessidade

![Windows, macOS, Linux, Android, iOS e servidores](../assets/ilustracoes/sistemas-operacionais.svg)

- **Windows, macOS e Linux** aparecem em notebooks e desktops.
- **Android e iOS** foram desenhados para toque, bateria e sensores. O Android usa o kernel Linux.
- **Windows Server** e distribuições **Linux para servidores** (Ubuntu Server, Debian, Red Hat...) priorizam estabilidade e serviços em rede.

> ⚠️ **Servidor é um papel, não um tipo de caixa.** Um servidor pode ser físico ou virtual, e o Linux não existe só em servidores: nesta aula ele roda dentro do notebook usado na demonstração.

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Sistemas operacionais](../assets/diagramas/02-sistemas.svg)

</details>

---

## 3️⃣ Redes e cliente-servidor: um pedido de ponta a ponta

![Profissional no navegador acessando um sistema fictício num servidor ligado a um banco de dados](../assets/diagramas/cliente-servidor.svg)

| Termo | Em uma frase |
|---|---|
| **Cliente** | quem pede o serviço, por exemplo o navegador do profissional |
| **Servidor** | quem presta o serviço (a aplicação institucional) |
| **Rede** | o caminho por onde pedidos e respostas viajam |
| **Endereço IP** | o "endereço postal" de cada equipamento na rede |
| **Aplicação** | o sistema que recebe o pedido e aplica as regras |
| **Banco de dados** | onde os registros ficam organizados e consultáveis |
| **Intranet × Internet** | rede de uso restrito da instituição × rede mundial de redes |

> 🗣️ **Pergunta:** quando você consulta um sistema, quais componentes enxerga e quais ficam nos bastidores?

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Da estação ao serviço](../assets/diagramas/03-cliente-servidor.svg)

</details>

---

## 4️⃣ Virtualização: vários computadores dentro de um

![Computador físico comparado a hardware com hipervisor e máquinas virtuais](../assets/diagramas/virtualizacao.svg)

O **hipervisor** divide processador, memória e disco de uma máquina física entre várias **máquinas virtuais (VMs)**. Cada VM tem o seu **sistema operacional convidado** e se comporta como um computador completo.

## 5️⃣ Contêineres: leves e isolados

![Máquinas virtuais comparadas a contêineres](../assets/diagramas/vm-vs-conteiner.svg)

| | Máquina virtual | Contêiner |
|---|---|---|
| Leva consigo | sistema operacional completo | só a aplicação e o que ela precisa |
| Kernel | próprio, do SO convidado | **compartilhado** com o hospedeiro |
| Peso e início | maior, em minutos | menor, em segundos |
| Analogia | uma sala com sua própria estrutura | uma estação de trabalho padronizada numa sala comum |

> ℹ️ Não vamos usar Docker nem Kubernetes hoje. Basta saber que essas tecnologias existem e onde se encaixam.

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Virtualização e contêineres](../assets/diagramas/04-vms-conteineres.svg)

</details>

---

## 6️⃣ Nuvem: recursos sob demanda

![Nuvem com servidores, armazenamento, bancos, aplicações, processamento e IA](../assets/diagramas/nuvem-servicos.svg)

**Nuvem** é a disponibilização de recursos e serviços computacionais **sob demanda**, normalmente pela rede: servidores, armazenamento, bancos de dados, aplicações, processamento de dados e serviços de IA. Pode ser pública, privada ou híbrida.

<details>
<summary>📌 <b>Resumo em uma tela</b></summary>

![Computação em nuvem](../assets/diagramas/05-nuvem.svg)

</details>

---

## 🗺️ O mapa completo

As peças **podem** se combinar assim, mas uma arquitetura real não precisa ter todas elas:

```mermaid
flowchart TB
    U["👤 Profissional"] --> C["💻 Cliente<br/>navegador"]
    C -->|"rede: intranet ou internet"| A["🧩 Aplicação"]
    A --> D[("🗄️ Banco de dados")]
    A -. "pode rodar em" .-> K["📦 Contêiner"]
    A -. "pode rodar em" .-> V["🖥️ Máquina virtual"]
    A -. "pode rodar em" .-> F["🏢 Servidor físico"]
    K --> SO["⚙️ Sistema operacional + kernel"]
    V --> H["🧱 Hipervisor"]
    H --> HW["🔩 Hardware"]
    SO --> HW
    F --> HW
    N["☁️ Nuvem: tudo isso oferecido sob demanda"] -.-> V
    N -.-> K
    N -.-> D
```

---

## 🐍 Dentro de todo esse universo, onde entra o Python?

> ### Python é uma **aplicação**, um interpretador, que lê as **nossas instruções** e pede ao sistema operacional que as execute.

Ele pode rodar num notebook, numa VM, num servidor, num contêiner ou na nuvem. Em qualquer um desses lugares, o trabalho é o mesmo:

![Do raciocínio humano às instruções em Python, ao interpretador e ao resultado](../assets/ilustracoes/raciocinio-para-codigo.svg)

---

### ➡️ E agora?

Já sabemos **onde** o Python mora. Agora vamos conhecer **o nosso** ambiente: o computador usado na aula, com Windows, WSL 2, Ubuntu, Git e Python, e executar o primeiro programa.

> 🕵️ **No laboratório virtual (Caso Rio Morto):** este conteúdo aparece no **Capítulo 00 · A história começa**, com a história continuando de onde parou. [▶️ Abrir no Colab](https://colab.research.google.com/github/eduardoandradej/python-do-raciocinio-a-execucao/blob/main/colab/00_a_historia_comeca.ipynb) · [📖 Ler o capítulo no GitHub](../colab/README.md#capítulo-00--a-história-começa)

<div align="center">

[← 00 Boas-vindas](../00-boas-vindas/README.md) · [🏠 Início](../README.md) · [🟦 Parte 1](../PARTE_1.md) · **[02 Ambiente de execução →](../02-ambiente-de-execucao/README.md)**

</div>
