# PhishGuard 

## 1. Visão Geral

## 2. Apresentação

O PhishGuard é um projeto de software voltado à identificação de características associadas a ataques de phishing em URLs. A ferramenta tem como finalidade analisar a estrutura de endereços eletrônicos, identificar indicadores potencialmente suspeitos e apresentar uma avaliação de risco acompanhada das justificativas encontradas durante a análise.

## 3. Problema

O phishing é uma técnica de engenharia social utilizada para induzir pessoas a acessar páginas fraudulentas, fornecer informações confidenciais ou realizar ações que comprometam sua segurança. Uma das formas de disseminação desse tipo de ameaça ocorre por meio de URLs que imitam endereços legítimos ou apresentam características que dificultam a identificação de sua natureza suspeita. Nesse contexto, surge a necessidade de uma ferramenta capaz de analisar características estruturais de URLs e auxiliar na identificação de possíveis indicadores de phishing.

## 4. Justificativa

O desenvolvimento do PhishGuard busca contribuir para o estudo e a aplicação prática de conceitos de cibersegurança, análise de URLs e desenvolvimento de software. Além de abordar um problema relevante na segurança digital, o projeto permitirá aplicar conhecimentos de Python, engenharia de software, testes automatizados, desenvolvimento de APIs e práticas de integração contínua. A proposta também considera a importância da explicabilidade, permitindo que os resultados apresentados sejam acompanhados dos indicadores que contribuíram para a avaliação de risco.

## 5. Objetivo Geral

Desenvolver uma ferramenta capaz de analisar URLs, identificar características associadas a possíveis tentativas de phishing e apresentar uma classificação de risco baseada nos indicadores encontrados.

## 6. Objetivos Específicos

- Analisar e interpretar a estrutura de URLs.
- Extrair informações relevantes de domínios e endereços eletrônicos.
- Identificar características frequentemente associadas a URLs utilizadas em ataques de phishing.
- Desenvolver um mecanismo de pontuação de risco.
- Apresentar os indicadores identificados e suas respectivas justificativas.
- Implementar testes automatizados para validar o funcionamento do sistema.
- Disponibilizar as funcionalidades por meio de uma API REST em uma etapa posterior.
- Aplicar práticas de versionamento, documentação e automação de testes.

## 7. Público-alvo

O PhishGuard é destinado principalmente a estudantes e profissionais interessados em segurança da informação, desenvolvimento de software e análise de ameaças digitais.

A ferramenta também poderá servir como recurso educacional para demonstrar características estruturais frequentemente encontradas em URLs suspeitas.

## 8. Proposta de Solução

A solução consiste no desenvolvimento de um analisador de URLs baseado inicialmente em regras e características estruturais.

O funcionamento previsto contempla as seguintes etapas:

1. Recebimento de uma URL.
2. Validação e interpretação de sua estrutura.
3. Extração de informações relevantes.
4. Identificação de indicadores potencialmente suspeitos.
5. Cálculo de uma pontuação de risco.
6. Apresentação do resultado acompanhado das justificativas.

A classificação produzida terá caráter indicativo e não representará uma confirmação definitiva de que determinado endereço é malicioso.

## 9. Tecnologias Previstas

- **Python:** desenvolvimento da lógica principal.
- **Pytest:** execução de testes automatizados.
- **FastAPI:** construção da API REST.
- **Docker:** conteinerização da aplicação.
- **Git e GitHub:** versionamento e hospedagem do código.
- **GitHub Actions:** automação de testes e integração contínua.