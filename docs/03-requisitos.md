# PhishGuard — Especificação de Requisitos

## 1. Introdução

### 1.1 Objetivo

Este documento tem como objetivo especificar os requisitos funcionais e não funcionais do PhishGuard, estabelecendo as funcionalidades esperadas e as características de qualidade que deverão ser consideradas durante o desenvolvimento do sistema.

Os requisitos aqui definidos servirão como referência para a implementação, validação e testes da aplicação.

### 1.2 Escopo do Sistema

O PhishGuard é uma aplicação de linha de comando desenvolvida em Python, destinada à análise estrutural de URLs e à identificação de indicadores potencialmente associados a ataques de phishing.

O sistema deverá receber um endereço eletrônico, interpretar sua estrutura, identificar características suspeitas e apresentar uma avaliação de risco acompanhada das respectivas justificativas.

### 1.3 Definições e Siglas

- **URL (Uniform Resource Locator):** endereço utilizado para localizar um recurso na internet.
- **Phishing:** técnica de engenharia social utilizada para induzir pessoas a fornecer informações ou realizar ações fraudulentas.
- **CLI (Command-Line Interface):** interface que permite a interação com um programa por meio de comandos no terminal.
- **MVP (Minimum Viable Product):** versão inicial de um produto que contempla suas funcionalidades essenciais.
- **RF:** requisito funcional.
- **RNF:** requisito não funcional.

## 2. Requisitos Funcionais

Os requisitos funcionais descrevem as operações e funcionalidades que o sistema deverá disponibilizar.

| Identificador | Descrição |
|---|---|
| RF01 | O sistema deverá permitir que o usuário informe uma URL para análise por meio da linha de comando. |
| RF02 | O sistema deverá validar a estrutura da URL informada. |
| RF03 | O sistema deverá extrair os componentes relevantes da URL, incluindo protocolo, domínio, subdomínio, porta, caminho, parâmetros e fragmento, quando presentes. |
| RF04 | O sistema deverá identificar indicadores estruturais potencialmente associados a phishing. |
| RF05 | O sistema deverá registrar os indicadores encontrados durante a análise. |
| RF06 | O sistema deverá calcular uma pontuação de risco com base nos indicadores identificados. |
| RF07 | O sistema deverá classificar o resultado da análise em níveis de risco. |
| RF08 | O sistema deverá apresentar ao usuário as justificativas relacionadas aos indicadores encontrados. |
| RF09 | O sistema deverá informar quando a URL apresentar uma estrutura inválida ou não puder ser analisada. |
| RF10 | O sistema deverá apresentar um relatório com o resultado da análise realizada. |

## 3. Requisitos Não Funcionais

Os requisitos não funcionais estabelecem características de qualidade, restrições técnicas e condições de operação do sistema.

| Identificador | Categoria | Descrição |
|---|---|---|
| RNF01 | Tecnologia | O sistema deverá ser desenvolvido utilizando Python. |
| RNF02 | Arquitetura | O código deverá ser organizado em módulos com responsabilidades bem definidas. |
| RNF03 | Manutenibilidade | A implementação deverá permitir a inclusão e alteração de indicadores de detecção sem exigir modificações extensas em outros componentes. |
| RNF04 | Testabilidade | O sistema deverá possuir testes automatizados utilizando Pytest. |
| RNF05 | Usabilidade | As informações apresentadas no terminal deverão ser claras e compreensíveis. |
| RNF06 | Segurança | O sistema não deverá acessar automaticamente as URLs submetidas para análise na primeira versão. |
| RNF07 | Confiabilidade | O sistema deverá tratar entradas inválidas e exceções sem encerrar inesperadamente a aplicação. |
| RNF08 | Explicabilidade | A classificação de risco deverá ser acompanhada das justificativas dos indicadores identificados. |
| RNF09 | Portabilidade | O projeto deverá permitir a instalação e execução em ambientes compatíveis com a versão de Python adotada. |

## 4. Critérios de Aceitação

Os critérios de aceitação estabelecem condições que deverão ser atendidas para considerar os requisitos implementados corretamente.

- **CA01:** o sistema deverá aceitar uma URL e iniciar seu processo de análise.
- **CA02:** os componentes da URL deverão ser extraídos e apresentados corretamente quando aplicáveis.
- **CA03:** indicadores definidos na metodologia de detecção deverão ser identificados conforme as regras implementadas.
- **CA04:** a pontuação de risco deverá ser calculada a partir dos indicadores encontrados.
- **CA05:** o resultado deverá apresentar uma classificação de risco e suas justificativas.
- **CA06:** URLs inválidas deverão receber tratamento adequado.
- **CA07:** os testes automatizados deverão validar os principais comportamentos do sistema.
