# EduRoutine: Seu Organizador de Rotina de Estudos

Este é um organizador de rotina de estudos simples via CLI (Command Line Interface) para estudantes, desenvolvido em Python.

## 📚 Descrição do Problema Real

Muitos estudantes enfrentam dificuldades em gerenciar seu tempo e organizar suas tarefas de estudo de forma eficaz. A procrastinação, a falta de clareza sobre o que precisa ser feito e a ausência de um plano de estudos estruturado são problemas comuns que levam à baixa produtividade e ao estresse. Esta aplicação, **EduRoutine**, surge como uma ferramenta simples e acessível para auxiliar estudantes a organizar suas rotinas de estudo, promovendo um ambiente mais produtivo e menos estressante.

## ✨ Proposta da Solução

O EduRoutine é uma aplicação de linha de comando (CLI) desenvolvida em Python que permite aos usuários:

*   **Adicionar tarefas de estudo**: Registre o título, descrição, categoria (ex: Matemática, Redação) e data de entrega.
*   **Listar tarefas**: Visualize todas as tarefas ou filtre por status (pendente/concluída).
*   **Marcar tarefas como concluídas**: Atualize o status de uma tarefa facilmente.
*   **Remover tarefas**: Exclua tarefas que não são mais relevantes.

Com uma interface intuitiva e foco na simplicidade, o EduRoutine visa ser um aliado para estudantes que buscam mais controle sobre seus compromissos acadêmicos.

## 🎯 Público-Alvo

Estudantes de todos os níveis (ensino fundamental, médio, superior, cursos técnicos) que:

*   Sentem dificuldade em organizar suas tarefas e prazos.
*   Buscam uma ferramenta leve e direta para gerenciar seus estudos.
*   Preferem interações via linha de comando.

## 🚀 Funcionalidades Principais

*   `eduroutine add`: Adiciona uma nova tarefa de estudo.
*   `eduroutine list`: Lista as tarefas existentes.
*   `eduroutine done <ID>`: Marca uma tarefa como concluída.
*   `eduroutine remove <ID>`: Remove uma tarefa.

## 🛠️ Tecnologias Utilizadas

*   **Python**: Linguagem de programação principal.
*   **Click**: Framework para criação de interfaces de linha de comando (CLI).
*   **Tabulate**: Biblioteca para formatação de dados em tabelas.
*   **Pytest**: Framework para testes automatizados.
*   **Ruff**: Linter e formatador de código Python.

## Estrutura do Projeto

```
eduroutine_final/
├── .vscode/             # Configurações do VS Code
│   ├── launch.json      # Configurações de depuração
│   └── settings.json    # Configurações do workspace
├── src/
│   └── eduroutine/
│       ├── __init__.py
│       ├── cli.py       # Lógica da interface de linha de comando
│       └── core.py      # Lógica principal do gerenciador de tarefas
├── tests/
│   └── test_core.py     # Testes unitários para a lógica principal
├── CHANGELOG.md         # Histórico de mudanças
├── LICENSE              # Licença do projeto
├── pyproject.toml       # Metadados do projeto e dependências (para build)
├── requirements.txt     # Dependências do projeto (para instalação via pip)
└── README.md            # Este arquivo
```

## Como Rodar o Projeto no VS Code (Windows 11)

Siga os passos abaixo para configurar e executar o projeto `EduRoutine` no Visual Studio Code no seu ambiente Windows 11.

### 1. Abrir o Projeto no VS Code

Abra a pasta `eduroutine_final` no VS Code. Você pode fazer isso de duas maneiras:

*   **Via VS Code:** Clique em `File > Open Folder...` e navegue até a pasta onde você extraiu `eduroutine_final`.
*   **Via Terminal (PowerShell ou CMD, se o VS Code estiver configurado):** Abra um terminal e execute:
    ```powershell
    code C:\caminho\para\sua\pasta\eduroutine_final
    ```
    (Substitua `C:\caminho\para\sua\pasta` pelo caminho real onde você extraiu o projeto).

### 2. Configurar e Ativar o Ambiente Virtual

É altamente recomendável usar um ambiente virtual para isolar as dependências do seu projeto. O VS Code pode detectar e ativar automaticamente o ambiente virtual se ele for criado na raiz do projeto.

1.  Abra o Terminal Integrado do VS Code (`Terminal > New Terminal`).
2.  No terminal, crie um ambiente virtual (se ainda não tiver um):
    ```powershell
    python -m venv .venv
    ```
3.  Ative o ambiente virtual:
    *   **Windows (PowerShell):**
        ```powershell
        .venv\Scripts\Activate.ps1
        ```
    *   **Windows (Command Prompt):**
        ```cmd
        .venv\Scripts\activate.bat
        ```

    Você verá `(.venv)` no prompt do terminal, indicando que o ambiente virtual está ativo.

### 3. Instalar as Dependências

Com o ambiente virtual ativo, instale as dependências listadas no `requirements.txt`:

```powershell
pip install -r requirements.txt
```

### 4. Instalar o Projeto em Modo Editável (Opcional, mas recomendado para desenvolvimento)

Para que o comando `eduroutine` seja reconhecido e para que você possa fazer alterações no código sem precisar reinstalar, instale o projeto em modo editável:

```powershell
pip install -e .
```

### 5. Executar o Aplicativo EduRoutine

Agora você pode usar o comando `eduroutine` no terminal (com o ambiente virtual ativo):

*   **Para ver a ajuda:**
    ```powershell
    eduroutine --help
    ```

*   **Para adicionar uma tarefa:**
    ```powershell
    eduroutine add
    ```
    (O programa solicitará o título, categoria e data de entrega interativamente.)

*   **Para listar tarefas:**
    ```powershell
    eduroutine list
    ```

*   **Para marcar uma tarefa como concluída (substitua `[ID_DA_TAREFA]` pelo ID real):**
    ```powershell
    eduroutine done [ID_DA_TAREFA]
    ```

*   **Para remover uma tarefa (substitua `[ID_DA_TAREFA]` pelo ID real):**
    ```powershell
    eduroutine remove [ID_DA_TAREFA]
    ```

## Configurações do VS Code (Opcional)

O projeto inclui uma pasta `.vscode` com configurações sugeridas para o VS Code, como o interpretador Python e configurações de depuração. Isso deve ser detectado automaticamente ao abrir a pasta.

## 🧪 Como Rodar os Testes

Certifique-se de ter o `pytest` instalado (já incluído nas dependências). No diretório raiz do projeto, execute:

```powershell
pytest
```

## 🧹 Como Rodar o Lint

Certifique-se de ter o `ruff` instalado (já incluído nas dependências). No diretório raiz do projeto, execute:

```powershell
ruff check .
ruff format .
```

## 🔄 Versionamento Semântico

A versão atual do projeto é `1.0.0`, seguindo o padrão [SemVer](https://semver.org/lang/pt-BR/). Você pode encontrar a versão no arquivo `pyproject.toml`.

## 👤 Autor

[Seu Nome Completo]

## 🔗 Link do Repositório Público

[https://github.com/YOUR_GITHUB_USERNAME/eduroutine](https://github.com/YOUR_GITHUB_USERNAME/eduroutine)

---

## 📜 Licença

Este projeto está licenciado sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.
