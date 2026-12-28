# 06 — Arquitetura do Sistema

## 1. Introdução

Este documento apresenta a arquitetura proposta para o PhishGuard, descrevendo a organização dos componentes, suas responsabilidades e a forma como se relacionam durante o processo de análise de URLs.

A arquitetura foi planejada para manter o sistema organizado, modular, de fácil manutenção e preparado para futuras evoluções.

## 2. Estilo Arquitetural

O PhishGuard utilizará uma **arquitetura modular**, na qual o sistema será dividido em componentes independentes, cada um responsável por uma função específica.

Essa abordagem permite separar as responsabilidades, facilitar a manutenção do código e possibilitar a realização de testes individuais nos módulos.

A aplicação será inicialmente desenvolvida como uma ferramenta de linha de comando (CLI), utilizando Python.

## 3. Componentes do Sistema

O sistema será organizado nos seguintes componentes:

### 3.1. Interface CLI

Responsável pela interação com o usuário, recebendo a URL que será analisada e apresentando o relatório com os resultados.

### 3.2. Analyzer

Responsável por coordenar o processo de análise, organizando a comunicação entre os demais módulos.

### 3.3. URL Parser

Responsável por interpretar a estrutura da URL e extrair seus componentes, como protocolo, domínio, subdomínio, porta, caminho, parâmetros e fragmento.

### 3.4. Detector

Responsável por examinar os componentes extraídos e identificar possíveis indicadores estruturais de phishing.

### 3.5. Scoring

Responsável por calcular a pontuação de risco com base nos indicadores identificados e nos pesos definidos na metodologia de detecção.

### 3.6. Classifier

Responsável por classificar o nível de risco da URL de acordo com a pontuação calculada.

### 3.7. Report

Responsável por organizar os resultados da análise, incluindo a URL avaliada, os indicadores encontrados, a pontuação e a classificação de risco.

## 4. Fluxo de Comunicação entre os Componentes

O processamento da análise seguirá a seguinte sequência:

1. A interface CLI recebe a URL informada pelo usuário.
2. O Analyzer recebe a solicitação e coordena o processamento.
3. O URL Parser interpreta a URL e extrai seus componentes.
4. O Detector examina os componentes e identifica possíveis indicadores suspeitos.
5. O Scoring calcula a pontuação de risco.
6. O Classifier determina o nível de risco correspondente.
7. O Report organiza as informações obtidas.
8. A interface CLI apresenta o resultado ao usuário.

## 6. Estrutura de Diretórios

A organização inicial do projeto será:

```text
PhishGuard/
│
├── src/
│   └── phishguard/
│       ├── __init__.py
│       ├── main.py
│       ├── analyzer.py
│       ├── url_parser.py
│       ├── detector.py
│       ├── scoring.py
│       ├── classifier.py
│       └── report.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_url_parser.py
│   ├── test_detector.py
│   ├── test_scoring.py
│   └── test_classifier.py
│
├── docs/
│
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

Essa estrutura poderá ser ajustada durante a implementação, conforme as necessidades identificadas no desenvolvimento.

## 7. Tecnologias e Ferramentas

As tecnologias previstas para o desenvolvimento são:

- **Python:** linguagem principal da aplicação.
- **Pytest:** ferramenta para execução de testes automatizados.
- **Git:** controle de versão.
- **GitHub:** hospedagem do repositório e gerenciamento do projeto.

FastAPI, Docker e GitHub Actions estão previstos para etapas futuras de evolução do projeto.

## 8. Decisões Arquiteturais

As principais decisões adotadas são:

- Utilizar arquitetura modular para separar as responsabilidades.
- Desenvolver inicialmente uma aplicação CLI.
- Manter a lógica de análise separada da interface com o usuário.
- Permitir testes individuais dos componentes.
- Utilizar regras estruturais e indicadores explicáveis na primeira versão.
- Não realizar acesso automático às URLs analisadas.