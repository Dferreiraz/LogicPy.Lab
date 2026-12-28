# 🐍 Practice Projects

<p align="center">
  <strong>Projetos práticos de lógica de programação com Python</strong><br>
  <em>Python • Programação Back-End • Aplicações CLI</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.x">
  <img src="https://img.shields.io/badge/Paradigma-Programação%20Procedural-blue" alt="Programação Procedural">
  <img src="https://img.shields.io/badge/Origem-Hashtag%20Treinamentos-orange" alt="Hashtag Treinamentos">
  <img src="https://img.shields.io/badge/Status-Em%20desenvolvimento-orange" alt="Status">
</p>

<p align="center">
  <a href="#-sobre">Sobre</a> •
  <a href="#-projetos">Projetos</a> •
  <a href="#-conceitos-praticados">Conceitos</a> •
  <br>
  <a href="#-tecnologias">Tecnologias</a> •
  <a href="#-como-executar">Como executar</a> •
  <a href="#-autor">Autor</a>
</p>

---

## 💻 Sobre

O **Practice Projects** é uma coleção de projetos práticos desenvolvidos com Python após a participação no **Intensivão de Python da Hashtag Treinamentos**.

O diretório reúne aplicações criadas para consolidar os conhecimentos adquiridos durante o intensivo, transformando conceitos teóricos em soluções funcionais. Os projetos exploram fundamentos da lógica de programação, manipulação de dados, estruturas condicionais, laços de repetição e desenvolvimento de aplicações executadas pelo terminal (CLI).

Cada aplicação possui uma proposta independente, com funcionalidades e desafios próprios, permitindo desenvolver o raciocínio lógico e aprimorar gradualmente as habilidades de programação.

### 🎯 Objetivos

- Consolidar os conhecimentos adquiridos no Intensivão de Python.
- Desenvolver o raciocínio lógico e a capacidade de resolver problemas.
- Aplicar os fundamentos da linguagem Python em situações práticas.
- Trabalhar com estruturas condicionais e laços de repetição.
- Manipular strings, listas, dicionários e outras estruturas de dados.
- Desenvolver aplicações interativas executadas pelo terminal.
- Implementar validações de entrada e regras de negócio.
- Explorar a organização e a reutilização de código por meio de funções.
- Registrar a evolução do aprendizado por meio de projetos práticos.

---

## 🚀 Projetos

O diretório reúne projetos independentes, cada um com objetivos e conceitos específicos.

| Projeto | Descrição | Principais conceitos |
|---|---|---|
| **Guessing Game** | Jogo de adivinhação em que o usuário precisa descobrir um número gerado aleatoriamente. | `while`, condicionais, módulo `random` e validações. |
| **Password Manager** | Gerador de senhas aleatórias com quantidade, comprimento e caracteres especiais configuráveis. | Strings, módulos `random` e `string`, funções, parâmetros e validação. |
| **ATM Simulator** | Simulador de caixa eletrônico com operações bancárias básicas. | Regras de negócio, condicionais, funções e controle de saldo. |
| **Tic-Tac-Toe** | Implementação do jogo da velha com controle de turnos e identificação de resultados. | Listas, laços de repetição, algoritmos e lógica de jogos. |

---

## 🧠 Conceitos praticados

Os projetos permitem trabalhar diferentes fundamentos da programação, aplicando os conhecimentos de acordo com as funcionalidades e necessidades de cada aplicação.

**Lógica de programação**

- Variáveis e tipos de dados.
- Operadores aritméticos, relacionais e lógicos.
- Estruturas condicionais (`if`, `elif` e `else`).
- Laços de repetição (`for` e `while`).
- Funções, parâmetros e valores de retorno.
- Validação de entradas e tratamento de situações inesperadas.

**Python e manipulação de dados**

- Manipulação de strings.
- Listas e dicionários.
- Geração de números aleatórios.
- Formatação de textos e valores monetários.
- Importação e utilização de módulos.
- Organização e reutilização de código.

**Desenvolvimento de aplicações CLI**

- Entrada e saída de dados pelo terminal.
- Criação de menus interativos.
- Controle de estado de uma aplicação.
- Implementação de regras de negócio.
- Desenvolvimento de jogos e simuladores.

---

## 🛠 Tecnologias

As seguintes tecnologias e ferramentas são utilizadas no desenvolvimento dos projetos.

### Linguagem e bibliotecas

- **Python 3.x** — Linguagem principal utilizada na implementação da lógica e no desenvolvimento das aplicações.
- **`random`** — Geração de números aleatórios para funcionalidades como o Guessing Game.
- **`string`** — Recursos para manipulação de caracteres e strings.
- **`getpass`** — Entrada de informações no terminal sem exibir o texto digitado, quando apropriado.

### Ferramentas

- **Visual Studio Code** — Ambiente de desenvolvimento.
- **Terminal / CLI** — Execução e interação com as aplicações.
- **Git** — Controle de versão.
- **GitHub** — Hospedagem do código e acompanhamento da evolução dos projetos.

---

## ⚡ Pré-requisitos

Antes de executar os projetos, certifique-se de ter o Python 3 instalado em sua máquina.

Verifique a instalação utilizando:

```bash
python --version
```

Em alguns sistemas, pode ser necessário utilizar:

```bash
python3 --version
```

---

## 🚀 Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/Dferreiraz/LogicPy.Lab.git
```

### 2. Entre no diretório dos projetos

```bash
cd LogicPy.Lab/practice-projects
```

### 3. Escolha um projeto

Execute o arquivo principal do projeto desejado pelo terminal.

**Guessing Game**

```bash
python guessing-game/main.py
```

**Password Manager**

```bash
python password-manager/main.py
```

**ATM Simulator**

```bash
python atm/main.py
```

**Tic-Tac-Toe**

```bash
python tic-tac-toe/main.py
```

> **Observação:** dependendo do sistema operacional e da instalação do Python, utilize `python3` no lugar de `python`. Os comandos pressupõem que os arquivos principais estejam organizados conforme a estrutura indicada neste README.

---

## 📂 Estrutura do diretório

```text
practice-projects/
│
├── atm/
│   └── main.py
│
├── guessing-game/
│   └── main.py
│
├── password-manager/
│   └── main.py
│
├── tic-tac-toe/
│   └── main.py
│
└── README.md
```

> A estrutura representa a organização inicial dos projetos. Arquivos adicionais poderão ser incluídos em cada diretório conforme a evolução e a complexidade das aplicações.

---

## 👨‍💻 Autor

Desenvolvido por **Davi Ferreira** como parte da jornada de aprendizado em lógica de programação e desenvolvimento de software.

<p>
  <a href="https://github.com/Dferreiraz">
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">
  </a>
  <a href="https://br.linkedin.com/in/davirobertoferreira">
    <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn">
  </a>
</p>

---

## Visual Proof (Screenshots)

Capturas reais da execução completa de cada aplicação CLI, com código-fonte e saída no terminal, organizadas em [`docs/assets/practice-projects/`](../docs/assets/practice-projects/).

| Projeto | Preview |
|---|---|
| **ATM Simulator** | ![Simulador de caixa eletrônico com depósito e consulta de saldo](../docs/assets/practice-projects/atm/atm-simulator.png) |
| **Guessing Game** | ![Jogo de adivinhação com dicas e acerto em três tentativas](../docs/assets/practice-projects/guessing-game/guessing-game.png) |
| **Password Manager** | ![Gerador de senhas com três senhas de 16 caracteres](../docs/assets/practice-projects/password-manager/password-manager.png) |
| **Tic-Tac-Toe** | ![Partida de jogo da velha vencida pelo jogador X](../docs/assets/practice-projects/tic-tac-toe/tic-tac-toe.png) |
