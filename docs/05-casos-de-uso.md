# 05 — Casos de Uso

## 1. Introdução

Este documento apresenta os casos de uso do PhishGuard, descrevendo as interações entre o usuário e o sistema durante o processo de análise de URLs.

Os casos de uso têm como finalidade identificar as principais funcionalidades da aplicação e documentar como elas devem funcionar.

## 2. Ator do Sistema

### Usuário

Pessoa que utiliza o PhishGuard para analisar uma URL e consultar o resultado da avaliação de risco.

O usuário interage com o sistema por meio da interface de linha de comando (CLI).

## 3. Lista de Casos de Uso

| Identificador | Caso de uso | Descrição |
|---|---|---|
| UC01 | Informar URL | O usuário fornece uma URL para análise. |
| UC02 | Solicitar análise | O usuário inicia o processo de análise da URL. |
| UC03 | Validar URL | O sistema verifica se a URL possui uma estrutura válida para análise. |
| UC04 | Extrair componentes da URL | O sistema identifica os componentes da URL, como protocolo, domínio, subdomínio, caminho e parâmetros. |
| UC05 | Identificar indicadores suspeitos | O sistema verifica características estruturais que podem indicar risco de phishing. |
| UC06 | Calcular pontuação de risco | O sistema calcula uma pontuação com base nos indicadores encontrados. |
| UC07 | Classificar nível de risco | O sistema determina o nível de risco conforme a pontuação calculada. |
| UC08 | Visualizar resultado | O usuário consulta o relatório com a pontuação, classificação e indicadores identificados. |

## 4. Detalhamento dos Casos de Uso

### UC01 — Informar URL

- **Ator:** Usuário.
- **Objetivo:** Fornecer a URL que será analisada pelo PhishGuard.
- **Pré-condições:** O sistema deve estar disponível para execução.
- **Fluxo principal:**
  1. O usuário inicia o PhishGuard.
  2. O sistema solicita uma URL.
  3. O usuário informa a URL desejada.
  4. O sistema recebe a entrada.
- **Fluxo alternativo:** Caso o usuário não informe uma URL, o sistema solicita uma entrada válida.

### UC02 — Solicitar análise

- **Ator:** Usuário.
- **Objetivo:** Iniciar a análise de uma URL fornecida.
- **Pré-condições:** Uma URL deve ter sido informada.
- **Fluxo principal:**
  1. O usuário solicita a análise.
  2. O sistema recebe a solicitação.
  3. O sistema inicia a validação da URL.
- **Fluxo alternativo:** Caso não exista uma URL informada, o sistema solicita que o usuário forneça uma entrada.

### UC03 — Validar URL

- **Ator:** Sistema.
- **Objetivo:** Verificar se a URL apresenta uma estrutura válida para análise.
- **Pré-condições:** Uma URL deve ter sido recebida.
- **Fluxo principal:**
  1. O sistema recebe a URL.
  2. Verifica sua estrutura.
  3. Verifica a presença de um endereço de host identificável.
  4. Considera a URL válida para as próximas etapas.
- **Fluxo alternativo:** Caso a URL seja inválida ou não possua informações suficientes para análise, o sistema interrompe o processamento e informa o problema ao usuário.

### UC04 — Extrair componentes da URL

- **Ator:** Sistema.
- **Objetivo:** Identificar os componentes estruturais da URL.
- **Pré-condições:** A URL deve ter sido validada.
- **Fluxo principal:**
  1. O sistema identifica o protocolo.
  2. Extrai o domínio e o subdomínio, quando existentes.
  3. Identifica a porta, quando informada.
  4. Extrai o caminho, os parâmetros e o fragmento, quando existentes.
  5. Disponibiliza os componentes para análise.
- **Fluxo alternativo:** Caso algum componente seja inexistente, o sistema continua a análise com os demais componentes disponíveis.

### UC05 — Identificar indicadores suspeitos

- **Ator:** Sistema.
- **Objetivo:** Identificar características estruturais que possam indicar uma tentativa de phishing.
- **Pré-condições:** Os componentes da URL devem ter sido extraídos.
- **Fluxo principal:**
  1. O sistema examina os componentes da URL.
  2. Verifica a presença de endereços IP utilizados como host.
  3. Verifica a existência de subdomínios em excesso.
  4. Procura termos associados a situações suspeitas.
  5. Verifica o uso de encurtadores conhecidos.
  6. Analisa caracteres e representações que possam ocultar o endereço real.
  7. Registra os indicadores encontrados.
- **Fluxo alternativo:** Caso nenhum indicador seja identificado, o sistema registra que não foram encontrados indicadores suspeitos.

### UC06 — Calcular pontuação de risco

- **Ator:** Sistema.
- **Objetivo:** Calcular uma pontuação de risco com base nos indicadores identificados.
- **Pré-condições:** A etapa de identificação de indicadores deve ter sido concluída.
- **Fluxo principal:**
  1. O sistema consulta os indicadores encontrados.
  2. Atribui os pesos definidos na metodologia de detecção.
  3. Calcula a pontuação total.
  4. Limita o resultado à escala estabelecida.
- **Fluxo alternativo:** Caso nenhum indicador seja encontrado, a pontuação calculada será zero.

### UC07 — Classificar nível de risco

- **Ator:** Sistema.
- **Objetivo:** Determinar o nível de risco associado à URL analisada.
- **Pré-condições:** A pontuação de risco deve ter sido calculada.
- **Fluxo principal:**
  1. O sistema recebe a pontuação calculada.
  2. Compara o resultado com as faixas de classificação estabelecidas.
  3. Define o nível de risco correspondente.
- **Fluxo alternativo:** Caso a pontuação esteja fora dos limites previstos, o sistema aplica as regras de validação da pontuação antes de classificá-la.

### UC08 — Visualizar resultado

- **Ator:** Usuário.
- **Objetivo:** Consultar o resultado da análise realizada.
- **Pré-condições:** O processamento da URL deve ter sido concluído.
- **Fluxo principal:**
  1. O sistema apresenta a URL analisada.
  2. Exibe os indicadores suspeitos identificados.
  3. Apresenta a pontuação de risco.
  4. Exibe a classificação de risco.
  5. Apresenta uma explicação dos resultados.
  6. Informa que a classificação é indicativa e não representa uma confirmação definitiva de phishing.
- **Fluxo alternativo:** Caso nenhum indicador seja encontrado, o sistema informa que não foram identificadas características suspeitas na análise estrutural.

## 5. Relacionamento entre os Casos de Uso

O processo de análise segue uma sequência de etapas:

1. O usuário informa uma URL.
2. O usuário solicita a análise.
3. O sistema valida a URL.
4. O sistema extrai seus componentes.
5. O sistema identifica possíveis indicadores suspeitos.
6. O sistema calcula a pontuação de risco.
7. O sistema classifica o nível de risco.
8. O sistema apresenta o resultado ao usuário.

## 6. Observações

- O PhishGuard realizará a análise a partir da estrutura textual da URL.
- O sistema não acessará automaticamente os endereços informados.
- A presença de indicadores suspeitos não confirma, isoladamente, que uma URL seja maliciosa.
- A classificação apresentada representa uma avaliação indicativa de risco.