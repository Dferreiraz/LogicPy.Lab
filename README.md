# 🐍 LogicPy.Lab

<p align="center">
  <strong>Laboratório de Lógica de Programação e Desenvolvimento com Python</strong><br>
  <em>Python • Fundamentos • Exercícios • Projetos práticos • Desenvolvimento de jogos</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.x">
  <img src="https://img.shields.io/badge/Estrutura-Estudos%20e%20Projetos-blue" alt="Estudos e projetos">
  <img src="https://img.shields.io/badge/Status-Curso%20conclu%C3%ADdo-brightgreen" alt="Status">
</p>

<p align="center">
  <a href="#-sobre-o-projeto">Sobre</a> •
  <a href="#-organização-do-repositório">Organização</a> •
  <a href="#-conteúdos-estudados">Conteúdos</a> •
  <a href="#-projetos-práticos">Projetos</a> •
  <br>
  <a href="#-como-executar">Como executar</a> •
  <a href="#-tecnologias">Tecnologias</a> •
  <a href="#-estrutura-do-repositório">Estrutura</a> •
  <a href="#-autor">Autor</a>
</p>

---

## 💻 Sobre o projeto

O **LogicPy.Lab** é um repositório dedicado ao estudo da linguagem Python, à prática de lógica de programação e ao desenvolvimento gradual de aplicações.

O laboratório centraliza exercícios realizados durante o curso de Programação em Python do **SENAI Frederico Jacob**, projetos práticos independentes e um espaço destinado a aplicações autorais. A organização separa o conteúdo de aprendizagem guiada dos projetos desenvolvidos para aplicar e consolidar os conhecimentos.

Além dos fundamentos da linguagem, o repositório já explora manipulação de arquivos, tratamento de exceções e desenvolvimento de jogos 2D com Pygame.

### 🎯 Objetivos

- Consolidar os fundamentos da linguagem Python.
- Desenvolver raciocínio lógico e capacidade de resolução de problemas.
- Praticar estruturas de dados, funções, modularização e tratamento de erros.
- Trabalhar com leitura, escrita e persistência de dados em arquivos.
- Conhecer bibliotecas externas e aplicá-las em projetos.
- Desenvolver aplicações interativas para terminal (CLI) e experiências gráficas.
- Aprimorar a organização, a legibilidade e a reutilização do código.
- Registrar a evolução dos estudos e dos projetos em um único repositório.

---

## 🗂 Organização do repositório

O repositório está dividido em três áreas principais:

| Diretório | Finalidade |
|---|---|
| **[`python-course/`](./python-course/)** | Exercícios, exemplos e atividades organizados por módulos do curso de Programação em Python do SENAI Frederico Jacob. |
| **[`practice-projects/`](./practice-projects/)** | Aplicações independentes desenvolvidas para praticar os conceitos estudados, incluindo projetos relacionados ao Intensivão de Python da Hashtag Treinamentos. |
| **[`personal-projects/`](./personal-projects/)** | Espaço reservado para aplicações autorais desenvolvidas a partir de ideias e objetivos próprios. |

Cada área possui um README próprio com informações complementares e orientações específicas.

---

## 📚 Estudos — Python Course

O diretório [`python-course/`](./python-course/) reúne os exercícios e exemplos desenvolvidos durante o curso. Os conteúdos estão organizados em módulos numerados para acompanhar a progressão dos estudos.

| Módulo | Conteúdo | Acesso |
|---|---|---|
| **00 — Environment Setup** | Preparação do ambiente, execução de scripts, comentários, módulos `os`, `sys` e `platform`, identificação do interpretador e versão do Python. | [Ver módulo](./python-course/00-environment-setup/) |
| **01 — Fundamentals** | Variáveis, tipos de dados, entrada de informações, conversão de tipos e operadores aritméticos, relacionais e booleanos, além de precedência. | [Ver módulo](./python-course/01-fundamentals/) |
| **02 — Control Flow** | Condicionais `if/elif/else`, condições compostas, `match/case`, laços `for` e `while`, contadores, acumuladores e desafios. | [Ver módulo](./python-course/02-control-flow/) |
| **03 — Data Structures** | Listas, tuplas e dicionários; criação, acesso, modificação, iteração e operações com coleções. | [Ver módulo](./python-course/03-data-structures/) |
| **04 — Functions** | Definição e reutilização de funções, parâmetros, argumentos, retorno de valores e escopo local e global. | [Ver módulo](./python-course/04-functions/) |
| **05 — Error Handling** | Exceções, `try/except/else/finally`, erros específicos, `raise` e validação de entradas. | [Ver módulo](./python-course/05-error-handling/) |
| **06 — Files and Data** | Leitura, escrita e acréscimo de conteúdo em arquivos, persistência de informações e tratamento de erros de arquivo. | [Ver módulo](./python-course/06-files-and-data/) |
| **07 — Libraries and APIs** | Introdução ao Pygame, criação de janelas, eventos, desenho, movimento, colisões, elementos de jogo e gerenciamento de estado; mecânicas avançadas e jogo completo. | [Ver módulo](./python-course/07-libraries-and-apis/) |

Os módulos **00 a 07 estão concluídos** e possuem material registrado no repositório. O planejamento de conteúdos futuros pode ser acompanhado no [README do Python Course](./python-course/README.md).

### 🗺️ Roadmap de estudo autônomo

Os módulos **00 a 07** representam a base do curso, já concluída. O aprofundamento do módulo 07 e os temas seguintes seguem como estudo autônomo, fora da carga horária do curso:

| Etapa | Tema | Status |
|---|---|---|
| **07 (aprofundamento)** | Mais mecânicas de jogos, estados e organização com Pygame | Estudo autônomo |
| **08** | Modules and Packages | Roadmap futuro |
| **09** | Object-Oriented Programming | Roadmap futuro |
| **10** | Advanced Python | Roadmap futuro |

### 🎮 Estudos com Pygame

O módulo 07 marca a introdução ao desenvolvimento de jogos com interface gráfica. Atualmente, os exercícios estão organizados em:

- **01 — Pygame Fundamentals:** janelas, cores, formas geométricas, eventos de teclado e mouse e movimentação de objetos.
- **02 — Game Mechanics:** exemplos de mecânicas como pontuação, itens, temas, vidas, colisões e escudo.
- **03 — Advanced Mechanics:** invulnerabilidade, dificuldade progressiva, recorde persistente, estados de jogo e som/feedback.
- **Base:** estrutura inicial de uma aplicação Pygame.

O jogo completo que reúne essas mecânicas está em [`python-course/projects/guardiao-estelar/`](./python-course/projects/guardiao-estelar/).

Esse conteúdo utiliza uma dependência externa, documentada em [`requirements.txt`](./python-course/07-libraries-and-apis/requirements.txt).

---

## 🚀 Projetos práticos

O diretório [`practice-projects/`](./practice-projects/) reúne aplicações desenvolvidas para transformar os conceitos estudados em programas funcionais.

| Projeto | Descrição | Conceitos praticados |
|---|---|---|
| **[Guessing Game](./practice-projects/guessing-game/)** | Jogo de adivinhação com número secreto, dicas, contador de tentativas e possibilidade de iniciar outra partida. | `while`, condicionais, módulo `random`, funções, validação e controle de estado. |
| **[Password Manager](./practice-projects/password-manager/)** | Gerador de senhas com quantidade, comprimento e inclusão opcional de caracteres especiais configuráveis. | Strings, módulos `random` e `string`, funções, parâmetros, laços e validação. |
| **[ATM Simulator](./practice-projects/atm/)** | Simulador de caixa eletrônico com consulta de saldo, depósitos, saques e menu interativo. | Funções, condicionais, laços, validação, formatação monetária e regras de negócio. |
| **[Tic-Tac-Toe](./practice-projects/tic-tac-toe/)** | Jogo da velha para dois jogadores, com alternância de turnos, validação de jogadas, vitória e empate. | Listas, índices, algoritmos, funções, laços e gerenciamento de estado. |

Cada projeto possui um README próprio com sua proposta, funcionalidades, conceitos praticados, tecnologias e instruções de execução.

---

## 🧪 Projetos pessoais

O diretório [`personal-projects/`](./personal-projects/) está reservado para aplicações autorais desenvolvidas de forma independente.

A proposta é utilizar esse espaço para explorar ideias próprias, experimentar bibliotecas e tecnologias, aplicar os conhecimentos adquiridos e desenvolver projetos com diferentes níveis de complexidade. Os projetos serão documentados individualmente à medida que forem iniciados.

---

## 🧠 Conteúdos estudados

Os materiais atuais abrangem diferentes etapas do desenvolvimento com Python.

**Fundamentos e lógica**
- Variáveis, tipos de dados e conversão de tipos.
- Entrada e saída de informações.
- Operadores aritméticos, relacionais e lógicos.
- Precedência de operadores e avaliação de expressões.
- Estruturas condicionais e laços de repetição.

**Estruturas e organização**
- Listas, tuplas e dicionários.
- Índices, slicing, iteração e operações com coleções.
- Funções, parâmetros, argumentos e valores de retorno.
- Escopo de variáveis e reutilização de código.

**Robustez e persistência**
- Tratamento de exceções e validação de entradas.
- Leitura e escrita de arquivos.
- Persistência de informações em arquivos de texto.
- Organização de menus e aplicações CLI.

**Bibliotecas e desenvolvimento de jogos**
- Importação e utilização de módulos.
- Pygame: janelas, eventos, desenho e controle de FPS.
- Movimento, colisões, pontuação, vidas e mecânicas de jogo.

---

## 🛠 Tecnologias

### Linguagem e bibliotecas

- **Python 3.x** — Linguagem utilizada nos exercícios e projetos.
- **Biblioteca padrão do Python** — Recursos nativos para lógica, manipulação de dados, arquivos e interação com o terminal.
- **`random`** — Geração de valores e escolhas aleatórias.
- **`string`** — Conjuntos de caracteres utilizados no gerador de senhas.
- **Pygame** — Biblioteca utilizada nos exercícios gráficos e de mecânicas de jogos.

### Ferramentas

- **Visual Studio Code** — Ambiente de desenvolvimento.
- **Terminal / CLI** — Execução dos scripts e interação com as aplicações.
- **Git** — Controle de versão.
- **GitHub** — Hospedagem do código e acompanhamento da evolução do laboratório.

---

## ⚡ Pré-requisitos

- Python 3 instalado.
- Git instalado para clonar o repositório.
- Terminal ou prompt de comando.
- Pygame instalado para executar os exercícios do módulo 07.

Verifique a instalação do Python:

```bash
python --version
```

Em alguns sistemas, utilize:

```bash
python3 --version
```

---

## 🚀 Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/Dferreiraz/LogicPy.Lab.git
```

### 2. Acesse a pasta

```bash
cd LogicPy.Lab
```

### 3. Abra no Visual Studio Code (opcional)

```bash
code .
```

### 4. Execute um exercício ou projeto

Os arquivos de estudo podem ser executados individualmente a partir da raiz do repositório. Por exemplo:

```bash
python python-course/01-fundamentals/variables-and-types/user_input.py
```

Para executar um projeto prático:

**Guessing Game**

```bash
python practice-projects/guessing-game/main.py
```

**Password Manager**

```bash
python practice-projects/password-manager/main.py
```

**ATM Simulator**

```bash
python practice-projects/atm/main.py
```

**Tic-Tac-Toe**

```bash
python practice-projects/tic-tac-toe/main.py
```

### 5. Instale a dependência do módulo 07 (Pygame)

A instalação é necessária apenas para executar os exercícios que utilizam Pygame:

```bash
python -m pip install -r python-course/07-libraries-and-apis/requirements.txt
```

Depois, execute um dos arquivos do módulo, por exemplo:

```bash
python python-course/07-libraries-and-apis/pygame/01-pygame-fundamentals/window.py
```

> **Observação:** dependendo do sistema operacional e da instalação do Python, utilize `python3` no lugar de `python`. Os caminhos acima consideram que os comandos são executados a partir da raiz do repositório.

---

## 📂 Estrutura do repositório

A árvore abaixo representa os diretórios e arquivos versionados na branch principal no momento desta atualização.

```text
LogicPy.Lab/
├── .editorconfig
├── .gitattributes
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml
├── personal-projects/
│   └── README.md
├── practice-projects/
│   ├── README.md
│   ├── atm/
│   │   ├── README.md
│   │   └── main.py
│   ├── guessing-game/
│   │   ├── README.md
│   │   └── main.py
│   ├── password-manager/
│   │   ├── README.md
│   │   └── main.py
│   └── tic-tac-toe/
│       ├── README.md
│       └── main.py
└── python-course/
    ├── 00-environment-setup/
    │   ├── README.md
    │   ├── comment_code.py
    │   ├── find_python.py
    │   ├── for_lines.py
    │   ├── hello_ambient.py
    │   ├── my_computer.py
    │   ├── version_python.py
    │   └── welcome_banner.py
    ├── 01-fundamentals/
    │   ├── README.md
    │   ├── arithmetic-operators/
    │   │   ├── README.md
    │   │   ├── arithmetic_operators.py
    │   │   ├── potency.py
    │   │   └── rest_division.py
    │   ├── boolean-operators/
    │   │   ├── README.md
    │   │   ├── can_i_drive.py
    │   │   ├── combination_of_operators.py
    │   │   ├── operated_and.py
    │   │   ├── operated_not.py
    │   │   ├── operated_or.py
    │   │   ├── true_false.py
    │   │   ├── truth_table_and.py
    │   │   └── truth_table_or.py
    │   ├── operator-precedence/
    │   │   ├── README.md
    │   │   ├── logical_with_comparison.py
    │   │   └── precedence.py
    │   ├── relational-operators/
    │   │   ├── README.md
    │   │   ├── comparing.py
    │   │   └── relational.py
    │   └── variables-and-types/
    │       ├── README.md
    │       ├── changing_the_value.py
    │       ├── save_value.py
    │       ├── type_conversion.py
    │       ├── use_variables_together.py
    │       └── user_input.py
    ├── 02-control-flow/
    │   ├── README.md
    │   ├── challenge/
    │   │   ├── README.md
    │   │   ├── conditional_python_challenge.py
    │   │   └── conditional_python_challenge_version_teacher.py
    │   ├── conditionals/
    │   │   ├── README.md
    │   │   ├── age_group.py
    │   │   ├── calculation_type_if.py
    │   │   ├── compound_condition.py
    │   │   ├── grade_classification.py
    │   │   ├── greater_than_two.py
    │   │   ├── if_else.py
    │   │   ├── if_simple.py
    │   │   └── simple_login.py
    │   ├── loops/
    │   │   ├── README.md
    │   │   ├── countdown_for.py
    │   │   ├── even_number_count_for.py
    │   │   ├── for_accumulator.py
    │   │   ├── for_basic.py
    │   │   ├── for_with_interval.py
    │   │   ├── mathematical_while.py
    │   │   ├── multiplication_table_while.py
    │   │   ├── user_mathematical_while.py
    │   │   ├── while_basic.py
    │   │   ├── while_boolean.py
    │   │   └── while_option.py
    │   └── match-case/
    │       ├── README.md
    │       └── calculator_match.py
    ├── 03-data-structures/
    │   ├── README.md
    │   ├── dictionaries/
    │   │   ├── README.md
    │   │   ├── agenda.py
    │   │   ├── basic_dictionary.py
    │   │   └── scroll_through_dictionary.py
    │   ├── lists/
    │   │   ├── README.md
    │   │   ├── accessing_items.py
    │   │   ├── average_calculation.py
    │   │   ├── create_list.py
    │   │   ├── list_of_numbers.py
    │   │   ├── list_without_quantity.py
    │   │   ├── modify_list.py
    │   │   ├── scroll_through_list.py
    │   │   ├── shopping_list.py
    │   │   └── slicing.py
    │   └── tuples/
    │       ├── README.md
    │       └── basic_tuple.py
    ├── 04-functions/
    │   ├── README.md
    │   ├── calculator_with_function.py
    │   ├── first_function.py
    │   ├── function_with_argument.py
    │   ├── function_with_decision.py
    │   ├── function_with_return.py
    │   ├── multiple_arguments.py
    │   ├── print_vs_return.py
    │   ├── reusing.py
    │   └── scope/
    │       ├── README.md
    │       ├── best_return.py
    │       ├── global_variable.py
    │       ├── global_word.py
    │       ├── local_does_not_leak.py
    │       ├── local_variable.py
    │       ├── parameter_and_local.py
    │       ├── read_global.py
    │       ├── same_name.py
    │       ├── scope_in_practice.py
    │       └── try_change_global.py
    ├── 05-error-handling/
    │   ├── README.md
    │   ├── break_error.py
    │   ├── custom_error.py
    │   ├── division_by_zero.py
    │   ├── else_finally.py
    │   ├── error_type.py
    │   ├── safe_calculator.py
    │   ├── try_except.py
    │   ├── valid_age.py
    │   └── validate_with_loop.py
    ├── 06-files-and-data/
    │   ├── README.md
    │   ├── diary.py
    │   ├── file_agenda.py
    │   ├── file_average.py
    │   ├── read_file.py
    │   ├── read_lines.py
    │   ├── safe_file.py
    │   ├── save_multiple_grades.py
    │   ├── save_name.py
    │   └── write_file.py
    ├── 07-libraries-and-apis/
    │   ├── README.md
    │   ├── pygame/
    │   │   ├── 01-pygame-fundamentals/
    │   │   │   ├── README.md
    │   │   │   ├── change_color.py
    │   │   │   ├── draw_on_click.py
    │   │   │   ├── flag.py
    │   │   │   ├── geometric_shapes.py
    │   │   │   ├── key_event.py
    │   │   │   ├── move_square.py
    │   │   │   └── window.py
    │   │   ├── 02-game-mechanics/
    │   │   │   ├── README.md
    │   │   │   ├── golden_star.py
    │   │   │   ├── high_score.py
    │   │   │   ├── shield.py
    │   │   │   └── themes_and_colors.py
    │   │   ├── 03-advanced-mechanics/
    │   │   │   ├── README.md
    │   │   │   ├── difficulty.py
    │   │   │   ├── game_states.py
    │   │   │   ├── invulnerability.py
    │   │   │   ├── persistent_score.py
    │   │   │   └── sound_and_feedback.py
    │   │   └── base/
    │   │       ├── README.md
    │   │       └── base.py
    │   └── requirements.txt
    ├── projects/
    │   └── guardiao-estelar/
    │       ├── README.md
    │       ├── audio.py
    │       ├── config.py
    │       ├── entities.py
    │       ├── game.py
    │       ├── main.py
    │       ├── storage.py
    │       └── ui.py
    └── README.md
```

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
