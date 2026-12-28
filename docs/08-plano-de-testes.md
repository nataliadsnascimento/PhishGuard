# 08 — Plano de Testes

## 1. Introdução

Este documento apresenta o planejamento dos testes do PhishGuard, estabelecendo os cenários que serão utilizados para verificar o funcionamento da aplicação.

## 2. Objetivos dos Testes

Os principais objetivos são:

- Verificar se URLs válidas são interpretadas corretamente.
- Identificar entradas inválidas e situações inesperadas.
- Validar a identificação dos indicadores suspeitos.
- Verificar o cálculo da pontuação de risco.
- Validar a classificação dos níveis de risco.
- Garantir que os resultados sejam apresentados corretamente.
- Identificar possíveis falhas durante o processamento.

## 3. Ferramenta de Testes

Será utilizada a ferramenta **Pytest**, framework de testes automatizados para Python.

O Pytest permitirá executar testes individuais e verificar se os resultados obtidos correspondem aos resultados esperados.

## 4. Tipos de Testes

### 4.1. Testes Unitários

Verificam o funcionamento individual dos módulos da aplicação.

Exemplos:

- Testar a extração dos componentes de uma URL.
- Testar a identificação de indicadores suspeitos.
- Testar o cálculo da pontuação.
- Testar a classificação do risco.

### 4.2. Testes de Integração

Verificam se os diferentes módulos funcionam corretamente quando utilizados em conjunto.

Exemplo:

- Verificar se uma URL passa pelo processo de análise e produz um relatório com os resultados esperados.

### 4.3. Testes de Validação de Entrada

Verificam o comportamento do sistema diante de diferentes entradas.

Exemplos:

- URL válida.
- URL inválida.
- Entrada vazia.
- URL sem host identificável.
- URL com componentes opcionais ausentes.

## 5. Cenários de Teste

| ID | Cenário | Resultado esperado |
|---|---|---|
| CT01 | Informar uma URL HTTPS válida | URL recebida e interpretada corretamente. |
| CT02 | Informar uma URL HTTP válida | URL recebida e interpretada corretamente. |
| CT03 | Informar uma entrada vazia | Sistema informa que uma URL deve ser fornecida. |
| CT04 | Informar uma URL com estrutura inválida | Sistema informa que a URL não pode ser analisada. |
| CT05 | Informar uma URL com endereço IP como host | Indicador correspondente identificado. |
| CT06 | Informar uma URL com excesso de subdomínios | Indicador correspondente identificado. |
| CT07 | Informar uma URL com termos suspeitos | Indicador correspondente identificado. |
| CT08 | Informar uma URL de encurtador conhecido | Indicador correspondente identificado. |
| CT09 | Informar uma URL com representação suspeita de caracteres | Indicador correspondente identificado quando aplicável. |
| CT10 | Informar uma URL com informação de usuário antes de `@` | Indicador correspondente identificado. |
| CT11 | Analisar uma URL sem indicadores suspeitos | Pontuação zero e classificação de baixo risco. |
| CT12 | Calcular a pontuação de vários indicadores | Soma dos pesos aplicada corretamente, respeitando o limite de 100. |
| CT13 | Classificar uma pontuação de risco | Classificação correspondente à faixa definida. |
| CT14 | Finalizar uma análise completa | Relatório apresentado com os dados esperados. |

## 6. Testes de Pontuação e Classificação

Também serão realizados testes específicos para verificar os limites das faixas de classificação.

| Pontuação | Resultado esperado |
|---|---|
| 0 | Baixo |
| 24 | Baixo |
| 25 | Moderado |
| 49 | Moderado |
| 50 | Alto |
| 74 | Alto |
| 75 | Crítico |
| 100 | Crítico |

Esses testes verificarão se os limites definidos na metodologia são respeitados.

## 7. Organização dos Testes

Os arquivos de teste serão organizados de acordo com os módulos da aplicação.

```text
tests/
├── test_analyzer.py
├── test_url_parser.py
├── test_detector.py
├── test_scoring.py
├── test_classifier.py
└── test_report.py
```

Cada arquivo será responsável por verificar o comportamento do módulo correspondente.

## 8. Critérios de Aprovação

Um teste será considerado aprovado quando o resultado obtido corresponder ao resultado esperado.

A primeira versão do PhishGuard será considerada apta para publicação quando:

- Os testes automatizados implementados forem aprovados.
- Os módulos principais apresentarem o comportamento esperado.
- Entradas inválidas forem tratadas adequadamente.
- A pontuação e a classificação respeitarem as regras estabelecidas.
- O relatório apresentar informações coerentes.
- Não existirem falhas conhecidas que impeçam o funcionamento básico da aplicação.

