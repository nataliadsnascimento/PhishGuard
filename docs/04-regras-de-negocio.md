# PhishGuard — Regras de Negócio

## 1. Objetivo

Este documento estabelece as regras de negócio que orientam o funcionamento do PhishGuard, definindo os critérios utilizados para analisar URLs, identificar indicadores potencialmente associados a phishing, calcular pontuações de risco e apresentar os resultados ao usuário.

As regras aqui descritas servirão como referência para a implementação dos mecanismos de análise e classificação do sistema.

## 2. Regras Gerais de Análise

**RN01 — Recebimento de URL**

O sistema deverá receber uma URL informada pelo usuário por meio da linha de comando.

**RN02 — Validação da URL**

Antes de iniciar a análise, o sistema deverá verificar se o endereço apresenta uma estrutura válida e se possui um host identificável.

**RN03 — Análise estrutural**

A análise deverá considerar os componentes da URL, incluindo protocolo, domínio, subdomínio, porta, caminho, parâmetros e fragmento, quando presentes.

**RN04 — Análise sem navegação**

O sistema deverá analisar a representação textual da URL, sem acessar automaticamente o endereço informado.

**RN05 — Identificação independente de indicadores**

Cada indicador deverá ser avaliado individualmente, permitindo identificar múltiplas características suspeitas em uma mesma URL.

## 3. Regras de Identificação de Indicadores

**RN06 — Utilização de endereço IP**

O sistema deverá identificar quando o host da URL for representado diretamente por um endereço IP, em vez de um nome de domínio.

**RN07 — Excesso de subdomínios**

O sistema deverá identificar URLs que apresentem uma quantidade elevada de níveis de subdomínio, conforme o limite definido na metodologia de detecção.

**RN08 — Presença de termos suspeitos**

O sistema deverá identificar a presença de palavras frequentemente utilizadas em contextos de phishing, como termos relacionados a autenticação, atualização de conta, confirmação de dados e verificação de acesso.

**RN09 — Uso de encurtadores**

O sistema deverá identificar domínios pertencentes a serviços conhecidos de encurtamento de URLs, quando contemplados pela lista de indicadores adotada.

**RN10 — Caracteres e representações suspeitas**

O sistema deverá identificar características como uso de caracteres incomuns, codificação percentual e representações de domínio que possam dificultar a identificação do endereço original.

**RN11 — Domínios visualmente semelhantes**

O sistema poderá identificar características de domínios que apresentem semelhanças visuais com nomes conhecidos, considerando técnicas como substituição de caracteres e uso de caracteres Unicode.

## 4. Regras de Pontuação de Risco

**RN12 — Atribuição de pontuação**

Cada indicador identificado poderá contribuir com uma pontuação específica para a avaliação de risco da URL.

**RN13 — Acúmulo de indicadores**

A pontuação total deverá considerar a combinação dos indicadores identificados durante a análise.

**RN14 — Limite de pontuação**

A pontuação final deverá respeitar uma escala previamente definida, evitando ultrapassar o limite máximo estabelecido.

**RN15 — Ausência de indicadores**

Quando nenhum indicador suspeito for identificado, a pontuação de risco deverá ser zero.

## 5. Regras de Classificação de Risco

**RN16 — Classificação por faixa de pontuação**

O sistema deverá classificar o resultado da análise de acordo com a pontuação final obtida.

A classificação inicial será organizada nas seguintes categorias:

| Pontuação | Classificação |
|---|---|
| 0 a 24 | Baixo risco |
| 25 a 49 | Risco moderado |
| 50 a 74 | Alto risco |
| 75 a 100 | Risco crítico |

**RN17 — Consistência da classificação**

A classificação deverá corresponder à faixa em que a pontuação final estiver inserida.

**RN18 — Natureza indicativa**

A classificação deverá representar uma avaliação baseada nos indicadores identificados, não constituindo confirmação definitiva de que a URL é maliciosa.

## 6. Regras de Apresentação dos Resultados

**RN19 — Exibição dos indicadores**

O sistema deverá apresentar os indicadores identificados durante a análise.

**RN20 — Justificativa dos resultados**

Cada indicador apresentado deverá possuir uma descrição que explique por que determinada característica foi considerada suspeita.

**RN21 — Exibição da pontuação**

O sistema deverá apresentar a pontuação final e a respectiva classificação de risco.

**RN22 — Transparência**

O resultado deverá informar que a avaliação é baseada em características estruturais e não substitui uma análise completa de segurança.

## 7. Tratamento de Situações Especiais

**RN23 — URL inválida**

Caso a URL informada não apresente uma estrutura válida, o sistema deverá interromper a análise e informar o problema ao usuário.

**RN24 — Entrada vazia**

Caso o usuário não informe uma URL, o sistema deverá apresentar uma mensagem solicitando uma entrada válida.

**RN25 — Erros inesperados**

O sistema deverá tratar exceções durante o processamento, evitando encerramentos inesperados sempre que possível.

**RN26 — Ausência de evidências suficientes**

Quando a análise não identificar indicadores suspeitos, o sistema deverá informar que nenhum indicador foi encontrado, sem afirmar que a URL é segura.