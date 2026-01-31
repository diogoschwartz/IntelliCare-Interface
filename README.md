# IntelliCare - Sistema de Triagem Assistiva

Bem-vindo ao **IntelliCare**, uma aplicação desktop moderna desenvolvida em Python com PyQt6 para triagem médica assistida. O sistema guia o paciente através de um questionário interativo para determinar a urgência do atendimento.

![IntelliCare Logo](assets/images/intellicare_logo_1769873674266.png)

## Funcionalidades

*   **Interface Moderna**: Design limpo e intuitivo com tema médico.
*   **Triagem Visual**: Perguntas acompanhadas de ilustrações e emojis.
*   **Bilíngue**: Perguntas em Português com tradução para Inglês.
*   **Navegação Rápida**: Use a tecla `Espaço` para selecionar automaticamente a primeira opção.
*   **Resultados Color-Coded**: Classificação de risco (Vermelho, Laranja, Amarelo, Verde).

## Instalação e Execução

Siga os passos abaixo para configurar o projeto em sua máquina.

### Pré-requisitos

*   Python 3.9 ou superior instalado.

### Passo 1: Clonar ou Baixar o Código

Se você tiver o git instalado:
```bash
git clone <url-do-repositorio>
cd pyqt-interface
```

### Passo 2: Criar um Ambiente Virtual

É altamente recomendado usar um ambiente virtual para isolar as dependências.

**No macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**No Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### Passo 3: Instalar Dependências

Com o ambiente virtual ativado, instale as bibliotecas necessárias:

```bash
pip install -r requirements.txt
```

### Passo 4: Rodar a Aplicação

Execute o arquivo principal:

```bash
python main.py
```

## Estrutura do Projeto

*   `main.py`: Ponto de entrada da aplicação.
*   `triage_logic.py`: Contém a árvore de decisão e lógica da triagem.
*   `ui/`: Contém os widgets da interface (Questionário, Splash Screen, etc.).
*   `assets/`: Imagens e folhas de estilo (QSS).

## Tecnologias

*   Python 3
*   PyQt6
*   Matplotlib (Placeholder para gráficos futuros)

---
Desenvolvido para demonstração de Sistema de Auto Atendimento Médico.
