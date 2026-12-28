# PhishGuard — Definição de Escopo

## 1. Objetivo do Documento

Este documento tem como objetivo delimitar o escopo do projeto PhishGuard, estabelecendo as funcionalidades que serão desenvolvidas na primeira versão do sistema, bem como os recursos que não fazem parte dessa entrega.

A definição do escopo busca orientar o desenvolvimento, estabelecer limites para o projeto e evitar a inclusão de funcionalidades que possam comprometer o planejamento inicial.

## 2. Escopo do Produto

O PhishGuard será desenvolvido inicialmente como uma aplicação de linha de comando (CLI), utilizando Python, com a finalidade de analisar URLs e identificar características associadas a possíveis tentativas de phishing.

A primeira versão será baseada em regras e indicadores estruturais, permitindo avaliar endereços eletrônicos, calcular uma pontuação de risco e apresentar justificativas para os resultados obtidos.

O sistema não terá como objetivo confirmar definitivamente se uma URL é maliciosa, mas fornecer uma análise indicativa que auxilie na identificação de possíveis ameaças.

## 3. Funcionalidades Incluídas

As seguintes funcionalidades fazem parte do escopo da primeira versão (MVP):

- Receber URLs por meio da linha de comando.
- Validar a estrutura dos endereços informados.
- Identificar componentes das URLs, como protocolo, domínio, subdomínio, caminho e parâmetros.
- Detectar características potencialmente suspeitas em URLs.
- Identificar indicadores associados a práticas de phishing.
- Calcular uma pontuação de risco com base nos indicadores encontrados.
- Classificar o resultado em níveis de risco.
- Apresentar justificativas para os indicadores identificados.
- Tratar entradas inválidas e possíveis erros durante a análise.

## 4. Funcionalidades Fora do Escopo

As funcionalidades abaixo não serão implementadas na primeira versão, podendo ser consideradas em futuras evoluções:

- Interface gráfica para interação com o usuário.
- API REST utilizando FastAPI.
- Integração com modelos de inteligência artificial e aprendizado de máquina.
- Consulta automática a bases externas de inteligência de ameaças.
- Verificação em tempo real da reputação de domínios.
- Navegação automática pelos endereços analisados.
- Monitoramento contínuo de URLs.
- Armazenamento persistente de histórico de análises.
- Sistema de autenticação e gerenciamento de usuários.

## 5. Restrições e Premissas

### 5.1 Restrições

- O desenvolvimento inicial será realizado utilizando Python.
- A aplicação será executada localmente por meio do terminal.
- A análise será baseada em regras e características estruturais das URLs.
- O sistema não deverá acessar automaticamente os endereços analisados.
- A classificação de risco não deverá ser apresentada como confirmação definitiva de atividade maliciosa.

### 5.2 Premissas

- O usuário deverá fornecer uma URL para análise.
- A análise dependerá das informações disponíveis na estrutura textual do endereço informado.
- Os indicadores utilizados serão definidos a partir de características conhecidas de URLs associadas a phishing.
- A arquitetura deverá permitir a inclusão de novas regras e funcionalidades em versões futuras.

## 6. Entregáveis

Ao final do desenvolvimento do MVP, espera-se obter:

- Aplicação funcional de análise de URLs.
- Código-fonte organizado e modularizado.
- Mecanismo de identificação de indicadores suspeitos.
- Sistema de pontuação e classificação de risco.
- Conjunto de testes automatizados utilizando Pytest.
- Documentação técnica do projeto.
- Repositório público no GitHub contendo o código e as instruções de utilização.

## 7. Critérios de Conclusão do MVP

O MVP será considerado concluído quando:

- A aplicação conseguir receber e analisar URLs.
- A estrutura dos endereços for interpretada corretamente.
- Os indicadores definidos forem identificados conforme as regras implementadas.
- A pontuação e a classificação de risco forem apresentadas.
- Os resultados incluírem justificativas compreensíveis.
- As entradas inválidas forem tratadas adequadamente.
- Os testes automatizados forem executados com sucesso.
- A documentação de instalação e utilização estiver disponível no repositório.