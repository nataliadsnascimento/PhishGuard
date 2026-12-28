# 07 — Metodologia de Detecção

## 1. Introdução

Este documento apresenta a metodologia utilizada pelo PhishGuard para identificar possíveis indicadores estruturais de phishing em URLs.

A primeira versão do sistema utilizará uma abordagem baseada em regras e heurísticas, analisando características textuais e estruturais dos endereços informados pelo usuário.

A análise não dependerá de inteligência artificial ou de consultas a serviços externos. O objetivo é fornecer uma avaliação explicável, indicando quais características contribuíram para a pontuação de risco.

## 2. Abordagem de Detecção

O PhishGuard utilizará regras predefinidas para identificar características que podem estar associadas a tentativas de phishing.

Cada indicador será analisado individualmente. Quando uma característica suspeita for identificada, o sistema registrará sua ocorrência e poderá atribuir uma pontuação de risco.

A presença de um indicador isolado não significa necessariamente que a URL seja maliciosa.

## 3. Indicadores de Phishing

Os seguintes indicadores serão considerados na primeira versão:

### 3.1. Utilização de endereço IP como host

Verifica se o endereço utiliza um endereço IP diretamente como host, em vez de um nome de domínio.

**Pontuação inicial:** 25 pontos.

### 3.2. Excesso de subdomínios

Verifica a presença de uma quantidade elevada de subdomínios, que pode ser utilizada para criar endereços confusos ou tentar disfarçar o domínio principal.

**Critério inicial:** três ou mais níveis de subdomínio.

**Pontuação inicial:** 10 pontos.

### 3.3. Presença de termos suspeitos

Verifica a presença de palavras ou expressões frequentemente utilizadas em mensagens de phishing, especialmente em contextos de autenticação, atualização de contas e confirmação de dados.

Exemplos:

- login;
- verify;
- account;
- update;
- secure;
- password;
- confirm.

**Pontuação inicial:** 15 pontos.

A ocorrência de termos isolados não será considerada prova de phishing. O indicador será avaliado em conjunto com as demais características.

### 3.4. Utilização de encurtadores de URL

Verifica se o endereço utiliza serviços conhecidos de encurtamento de URLs.

Esses serviços podem ocultar o destino original do endereço, dificultando a identificação do domínio real.

**Pontuação inicial:** 20 pontos.

A identificação será realizada por meio de uma lista de domínios de encurtadores mantida pelo projeto.

### 3.5. Caracteres ou representações suspeitas

Verifica a presença de características que possam dificultar a interpretação do endereço, como uso suspeito de caracteres codificados ou representações incomuns.

**Pontuação inicial:** 10 pontos.

A codificação de caracteres, por si só, não representa necessariamente uma ameaça. O indicador deverá considerar padrões que possam contribuir para ocultar informações relevantes da URL.

### 3.6. Utilização de informações de usuário na URL

Verifica a presença de informações antes do caractere `@` na autoridade da URL, recurso que pode confundir a interpretação do endereço real.

**Pontuação inicial:** 20 pontos.

## 4. Sistema de Pontuação

Cada indicador identificado poderá contribuir com uma quantidade específica de pontos para a avaliação de risco.

A pontuação será calculada pela soma dos pesos dos indicadores identificados, respeitando o limite máximo de 100 pontos.

A fórmula inicial será:

**Pontuação = soma dos pesos dos indicadores identificados**

O resultado será limitado ao intervalo de 0 a 100 pontos.

Para evitar pontuações duplicadas, cada indicador será contabilizado apenas uma vez por análise.

## 5. Classificação do Nível de Risco

Após o cálculo da pontuação, o sistema classificará a URL de acordo com as seguintes faixas:

| Pontuação | Classificação |
|---|---|
| 0 a 24 | Baixo |
| 25 a 49 | Moderado |
| 50 a 74 | Alto |
| 75 a 100 | Crítico |

Essas faixas são parâmetros iniciais do projeto e poderão ser ajustadas durante a etapa de testes.

## 6. Apresentação dos Resultados

O relatório apresentado pelo PhishGuard deverá conter:

- URL analisada;
- indicadores identificados;
- explicação de cada indicador;
- pontuação atribuída;
- pontuação total;
- classificação do nível de risco.

Caso nenhum indicador seja identificado, o sistema deverá apresentar pontuação zero e classificação de baixo risco, informando que não foram encontradas características suspeitas pelas regras implementadas.

Isso não significa que a URL seja comprovadamente segura.

## 7. Limitações da Metodologia

A metodologia apresenta algumas limitações:

- A análise considera características estruturais da URL.
- O sistema não acessa automaticamente os endereços analisados.
- A identificação depende das regras e listas implementadas.
- URLs legítimas podem apresentar características semelhantes às utilizadas em ataques de phishing.
- Novas técnicas de phishing podem não ser identificadas pelas regras existentes.
- A pontuação representa uma estimativa indicativa de risco, não uma confirmação de atividade maliciosa.

## 8. Evoluções Futuras

Em versões futuras, poderão ser incorporados:

- Análise de domínios visualmente semelhantes.
- Identificação de caracteres Unicode utilizados para imitar domínios legítimos.
- Integração com serviços de inteligência de ameaças.
- Consulta à reputação de domínios.
- Técnicas de aprendizado de máquina para auxiliar na classificação de URLs.

Essas funcionalidades não fazem parte do escopo inicial do MVP.
