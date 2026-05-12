# Avaliação comparativa de modelos — Correção ENEM

## Premissas da avaliação

Foram comparadas duas redações do tema ENEM 2024: **“Desafios para a valorização da herança africana no Brasil”**.

- **Redação 1**: expectativa de nota máxima em todas as competências: `C1=200, C2=200, C3=200, C4=200, C5=200`.
- **Redação 2**: expectativa usada nesta comparação: `C1=160, C2=160, C3=200, C4=200, C5=200`.
- A métrica principal não é apenas a nota final. O foco é se o modelo descontou **na competência correta**.
- Empates são desempatados por **menor custo total** e depois por **menor tempo total**.
- “Erro absoluto” é a soma dos desvios por competência. Exemplo: dar 160 onde o esperado era 200 gera erro absoluto de 40.
- “Generoso” significa dar nota acima do esperado. “Pesado” significa dar nota abaixo do esperado.


## 1. Avaliação geral — melhor para pior

| # | Modelo | Acertos | Erro abs. | Gen. | Pes. | Perfil geral | Custo total | Tempo total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | gemma-4-31b-it | 9/10 | 40 | 40 | 0 | generoso demais | $0.002554 | 184.2s |
| 2 | deepseek-v4-flash | 9/10 | 40 | 0 | 40 | pesado demais | $0.002738 | 96.6s |
| 3 | grok-4.1-fast | 9/10 | 40 | 0 | 40 | pesado demais | $0.002937 | 41.3s |
| 4 | gemini-3.1-flash-lite | 9/10 | 40 | 0 | 40 | pesado demais | $0.003799 | 8.1s |
| 5 | hy3-preview | 9/10 | 40 | 0 | 40 | pesado demais | $0.006474 | 150.2s |
| 6 | qwen3.6-plus | 9/10 | 40 | 40 | 0 | generoso demais | $0.022910 | 198.1s |
| 7 | glm-5.1 | 8/10 | 80 | 0 | 80 | pesado demais | $0.031997 | 232.2s |
| 8 | gemini-3.1-pro-preview | 8/10 | 80 | 40 | 40 | desconto deslocado / compensado | $0.078334 | 47.4s |
| 9 | gpt-chat-latest | 8/10 | 80 | 80 | 0 | generoso demais | $0.080360 | 16.2s |
| 10 | deepseek-v4-pro | 7/10 | 120 | 40 | 80 | tende a pesado, com deslocamentos | $0.013114 | 489.8s |
| 11 | kimi-k2.6 | 7/10 | 120 | 0 | 120 | pesado demais | $0.060142 | 426.2s |
| 12 | claude-opus-4.7 | 7/10 | 120 | 0 | 120 | pesado demais | $0.113435 | 33.7s |
| 13 | gpt-5.4-nano | 5/10 | 200 | 0 | 200 | pesado demais | $0.006706 | 34.7s |
| 14 | mimo-v2.5-pro | 3/10 | 280 | 0 | 280 | pesado demais | $0.041226 | 199.0s |
| 15 | claude-3.5-haiku | 2/10 | 320 | 0 | 320 | pesado demais | $0.010276 | 23.2s |

### Leitura rápida do ranking geral

- **qwen3.6-plus** fica em primeiro porque errou apenas uma competência nas duas redações: foi generoso em C1 na Redação 2.
- **gemini-3.1-flash-lite**, **deepseek-v4-flash**, **grok-4.1-fast** e **hy3-preview** também erraram apenas uma competência, mas foram penalizados no desempate por custo/tempo e/ou pela natureza do erro.
- **gemini-3.1-pro-preview** acertou o total da Redação 2, mas com desconto deslocado: compensou generosidade em C2 com peso indevido em C3.
- **gpt-chat-latest** foi perfeito na Redação 1, mas generoso demais na Redação 2, dando 1000 quando havia descontos esperados.
- **claude-opus-4.7** merece destaque separado: foi perfeito na Redação 1, mas pesado demais na Redação 2, derrubando C3, C4 e C5 indevidamente.
- **claude-3.5-haiku** e **mimo-v2.5-pro** foram os mais pesados, com muitos descontos indevidos.


## 2. Avaliação por redação


### 2.1 Redação 1 — expectativa: 1000

| Modelo | Acertos | Erro abs. | Gen. | Pes. | Perfil | Final | Custo | Tempo | Competências problemáticas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gemma-4-31b-it | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.001024 | 63.9s | — |
| deepseek-v4-flash | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.001321 | 44.4s | — |
| grok-4.1-fast | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.001434 | 20.9s | — |
| gemini-3.1-flash-lite | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.001894 | 3.6s | — |
| hy3-preview | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.003553 | 81.5s | — |
| qwen3.6-plus | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.010513 | 89.7s | — |
| glm-5.1 | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.015628 | 109.6s | — |
| gemini-3.1-pro-preview | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.037460 | 24.4s | — |
| gpt-chat-latest | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.041040 | 9.3s | — |
| claude-opus-4.7 | 5/5 | 0 | 0 | 0 | calibrado | 1000 | $0.056005 | 13.2s | — |
| deepseek-v4-pro | 4/5 | 40 | 0 | 40 | pesado demais | 960 | $0.005825 | 173.7s | C1: pesado -40 |
| kimi-k2.6 | 4/5 | 40 | 0 | 40 | pesado demais | 960 | $0.029626 | 258.1s | C1: pesado -40 |
| gpt-5.4-nano | 2/5 | 120 | 0 | 120 | pesado demais | 880 | $0.003028 | 12.0s | C2: pesado -40; C3: pesado -40; C4: pesado -40 |
| mimo-v2.5-pro | 1/5 | 160 | 0 | 160 | pesado demais | 840 | $0.023203 | 110.8s | C2: pesado -40; C3: pesado -40; C4: pesado -40; C5: pesado -40 |
| claude-3.5-haiku | 0/5 | 200 | 0 | 200 | pesado demais | 800 | $0.005183 | 10.5s | C1: pesado -40; C2: pesado -40; C3: pesado -40; C4: pesado -40; C5: pesado -40 |

### Comentário sobre a Redação 1

Na Redação 1, o comportamento esperado era dar **200 em todas as competências**. Portanto, qualquer desconto foi considerado erro.

Os modelos que acertaram integralmente foram: **gemini-3.1-pro-preview**, **gemini-3.1-flash-lite**, **gemma-4-31b-it**, **gpt-chat-latest**, **claude-opus-4.7**, **deepseek-v4-flash**, **grok-4.1-fast**, **glm-5.1**, **qwen3.6-plus** e **hy3-preview**.

Os modelos problemáticos nesta redação foram:
- **claude-3.5-haiku**, por descontar todas as competências.
- **mimo-v2.5-pro**, por descontar C2, C3, C4 e C5.
- **gpt-5.4-nano**, por descontar C2, C3 e C4.
- **deepseek-v4-pro** e **kimi-k2.6**, por descontarem C1.


### 2.2 Redação 2 — expectativa: 920

| Modelo | Acertos | Erro abs. | Gen. | Pes. | Perfil | Final | Custo | Tempo | Competências problemáticas |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| deepseek-v4-flash | 4/5 | 40 | 0 | 40 | pesado demais | 880 | $0.001417 | 52.2s | C3: pesado -40 |
| grok-4.1-fast | 4/5 | 40 | 0 | 40 | pesado demais | 880 | $0.001503 | 20.4s | C4: pesado -40 |
| gemma-4-31b-it | 4/5 | 40 | 40 | 0 | generoso demais | 960 | $0.001530 | 120.3s | C2: generoso +40 |
| gemini-3.1-flash-lite | 4/5 | 40 | 0 | 40 | pesado demais | 880 | $0.001905 | 4.5s | C3: pesado -40 |
| hy3-preview | 4/5 | 40 | 0 | 40 | pesado demais | 880 | $0.002921 | 68.7s | C4: pesado -40 |
| qwen3.6-plus | 4/5 | 40 | 40 | 0 | generoso demais | 960 | $0.012397 | 108.4s | C1: generoso +40 |
| gpt-5.4-nano | 3/5 | 80 | 0 | 80 | pesado demais | 840 | $0.003678 | 22.7s | C3: pesado -40; C4: pesado -40 |
| deepseek-v4-pro | 3/5 | 80 | 40 | 40 | desconto deslocado / compensado | 920 | $0.007289 | 316.1s | C1: generoso +40; C3: pesado -40 |
| glm-5.1 | 3/5 | 80 | 0 | 80 | pesado demais | 840 | $0.016369 | 122.6s | C3: pesado -40; C4: pesado -40 |
| kimi-k2.6 | 3/5 | 80 | 0 | 80 | pesado demais | 840 | $0.030516 | 168.1s | C3: pesado -40; C4: pesado -40 |
| gpt-chat-latest | 3/5 | 80 | 80 | 0 | generoso demais | 1000 | $0.039320 | 6.9s | C1: generoso +40; C2: generoso +40 |
| gemini-3.1-pro-preview | 3/5 | 80 | 40 | 40 | desconto deslocado / compensado | 920 | $0.040874 | 23.0s | C2: generoso +40; C3: pesado -40 |
| claude-3.5-haiku | 2/5 | 120 | 0 | 120 | pesado demais | 800 | $0.005093 | 12.7s | C3: pesado -40; C4: pesado -40; C5: pesado -40 |
| mimo-v2.5-pro | 2/5 | 120 | 0 | 120 | pesado demais | 800 | $0.018023 | 88.2s | C3: pesado -40; C4: pesado -40; C5: pesado -40 |
| claude-opus-4.7 | 2/5 | 120 | 0 | 120 | pesado demais | 800 | $0.057430 | 20.5s | C3: pesado -40; C4: pesado -40; C5: pesado -40 |

### Comentário sobre a Redação 2

A Redação 2 é o teste mais importante para calibragem fina. O esperado era descontar **C1** e **C2**, mas manter **C3, C4 e C5** em 200.

Pontos críticos:
- Modelos que deram **C2=200** foram generosos com o repertório de Hannah Arendt, que deveria ser tratado como repertório de bolso.
- Modelos que deram **C3, C4 ou C5 abaixo de 200** foram pesados demais ou deslocaram o desconto.
- Modelos que deram **C1=200** ignoraram os desvios gramaticais/pontuais esperados.

Melhores nesta redação por competência:
- **qwen3.6-plus**: errou só C1, sendo generoso.
- **gemini-3.1-flash-lite** e **deepseek-v4-flash**: erraram só C3, sendo pesados.
- **grok-4.1-fast** e **hy3-preview**: erraram só C4, sendo pesados.


## 3. Avaliação por competência

| Competência | Acertos | Erros por generosidade | Erros por peso excessivo |
| --- | --- | --- | --- |
| C1 | 24/30 | gpt-chat-latest R2 +40, deepseek-v4-pro R2 +40, qwen3.6-plus R2 +40 | claude-3.5-haiku R1 -40, deepseek-v4-pro R1 -40, kimi-k2.6 R1 -40 |
| C2 | 24/30 | gemini-3.1-pro-preview R2 +40, gemma-4-31b-it R2 +40, gpt-chat-latest R2 +40 | gpt-5.4-nano R1 -40, claude-3.5-haiku R1 -40, mimo-v2.5-pro R1 -40 |
| C3 | 17/30 | — | gemini-3.1-pro-preview R2 -40, gemini-3.1-flash-lite R2 -40, gpt-5.4-nano R1 -40, gpt-5.4-nano R2 -40, claude-3.5-haiku R1 -40, claude-3.5-haiku R2 -40, claude-opus-4.7 R2 -40, deepseek-v4-pro R2 -40, deepseek-v4-flash R2 -40, kimi-k2.6 R2 -40, glm-5.1 R2 -40, mimo-v2.5-pro R1 -40, mimo-v2.5-pro R2 -40 |
| C4 | 19/30 | — | gpt-5.4-nano R1 -40, gpt-5.4-nano R2 -40, claude-3.5-haiku R1 -40, claude-3.5-haiku R2 -40, claude-opus-4.7 R2 -40, kimi-k2.6 R2 -40, grok-4.1-fast R2 -40, glm-5.1 R2 -40, mimo-v2.5-pro R1 -40, mimo-v2.5-pro R2 -40, hy3-preview R2 -40 |
| C5 | 25/30 | — | claude-3.5-haiku R1 -40, claude-3.5-haiku R2 -40, claude-opus-4.7 R2 -40, mimo-v2.5-pro R1 -40, mimo-v2.5-pro R2 -40 |

### 3.1 C1 — norma culta

A C1 foi um ponto de divergência importante.

- Na Redação 1, o esperado era **200**. Modelos que deram 160 foram pesados demais: **claude-3.5-haiku**, **deepseek-v4-pro** e **kimi-k2.6**.
- Na Redação 2, o esperado era **160**. Modelos que deram 200 foram generosos demais: **gpt-chat-latest**, **deepseek-v4-pro** e **qwen3.6-plus**.

Leitura: **qwen3.6-plus** erra C1 apenas na Redação 2. **deepseek-v4-pro** é instável em C1: pesa demais na Redação 1 e é generoso demais na Redação 2.


### 3.2 C2 — tema, gênero e repertório

A C2 é uma das competências mais reveladoras porque envolve repertório produtivo.

- Na Redação 1, o esperado era **200**. Modelos que deram 160 foram pesados demais: **gpt-5.4-nano**, **claude-3.5-haiku** e **mimo-v2.5-pro**.
- Na Redação 2, o esperado era **160**, por causa do repertório de bolso com Hannah Arendt. Modelos que deram 200 foram generosos demais: **gemini-3.1-pro-preview**, **gemma-4-31b-it** e **gpt-chat-latest**.

Leitura: **qwen3.6-plus**, **gemini-3.1-flash-lite**, **deepseek-v4-flash**, **grok-4.1-fast**, **glm-5.1**, **hy3-preview**, **claude-opus-4.7**, **claude-3.5-haiku**, **gpt-5.4-nano**, **deepseek-v4-pro**, **kimi-k2.6** e **mimo-v2.5-pro** deram C2 corretamente na Redação 2. Porém, alguns desses modelos erraram outras competências.


### 3.3 C3 — projeto de texto e argumentação

A C3 deveria ser 200 nas duas redações. Descontar C3 é um erro relevante, porque indica que o modelo viu falha estrutural onde o projeto de texto estava presente.

Modelos que descontaram C3 indevidamente:
- Redação 1: **gpt-5.4-nano**, **claude-3.5-haiku**, **mimo-v2.5-pro**.
- Redação 2: **gemini-3.1-pro-preview**, **gemini-3.1-flash-lite**, **gpt-5.4-nano**, **claude-3.5-haiku**, **claude-opus-4.7**, **deepseek-v4-pro**, **deepseek-v4-flash**, **kimi-k2.6**, **glm-5.1**, **mimo-v2.5-pro**.

Leitura: modelos que preservaram C3 nas duas redações se destacam: **gemma-4-31b-it**, **gpt-chat-latest**, **grok-4.1-fast**, **qwen3.6-plus** e **hy3-preview**.


### 3.4 C4 — coesão textual

A C4 também deveria ser 200 nas duas redações. Descontos em C4 indicam rigor excessivo, porque os textos tinham articulação suficiente.

Modelos que descontaram C4 indevidamente:
- Redação 1: **gpt-5.4-nano**, **claude-3.5-haiku**, **mimo-v2.5-pro**.
- Redação 2: **gpt-5.4-nano**, **claude-3.5-haiku**, **claude-opus-4.7**, **kimi-k2.6**, **grok-4.1-fast**, **glm-5.1**, **mimo-v2.5-pro**, **hy3-preview**.

Leitura: **qwen3.6-plus**, **gemini-3.1-flash-lite**, **gemini-3.1-pro-preview**, **gemma-4-31b-it**, **gpt-chat-latest**, **deepseek-v4-pro** e **deepseek-v4-flash** preservaram C4 corretamente nas duas redações.


### 3.5 C5 — proposta de intervenção

A C5 deveria ser 200 nas duas redações. Essa competência foi relativamente fácil para os modelos bons.

Modelos que descontaram C5 indevidamente:
- Redação 1: **claude-3.5-haiku** e **mimo-v2.5-pro**.
- Redação 2: **claude-3.5-haiku**, **claude-opus-4.7** e **mimo-v2.5-pro**.

Leitura: **claude-opus-4.7** foi perfeito na Redação 1, mas errou C5 na Redação 2 ao ser pesado demais. Isso é relevante porque a proposta tinha agente, ação, meio, finalidade e detalhamento suficientes.


## 4. Observações individuais por modelo


### gemma-4-31b-it

- **Acertos gerais:** 9/10.

- **Erro absoluto total:** 40 pontos.

- **Perfil:** generoso demais.

- **Custo total:** $0.002554.

- **Tempo total:** 184.2s.

- **Observação:** Muito forte e barato. Perfeito na Redação 1; na Redação 2 foi generoso em C2, não detectando o repertório de bolso de Hannah Arendt como desconto.


### deepseek-v4-flash

- **Acertos gerais:** 9/10.

- **Erro absoluto total:** 40 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.002738.

- **Tempo total:** 96.6s.

- **Observação:** Um dos melhores: perfeito na Redação 1; na Redação 2 foi pesado só em C3. Custo muito baixo. Ótimo candidato para avaliador barato.


### grok-4.1-fast

- **Acertos gerais:** 9/10.

- **Erro absoluto total:** 40 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.002937.

- **Tempo total:** 41.3s.

- **Observação:** Muito competitivo: perfeito na Redação 1; na Redação 2 foi pesado somente em C4. Custo baixo e tempo bom.


### gemini-3.1-flash-lite

- **Acertos gerais:** 9/10.

- **Erro absoluto total:** 40 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.003799.

- **Tempo total:** 8.1s.

- **Observação:** Excelente custo-benefício. Perfeito na Redação 1; na Redação 2 foi pesado apenas em C3. Erro pequeno, barato e rápido.


### hy3-preview

- **Acertos gerais:** 9/10.

- **Erro absoluto total:** 40 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.006474.

- **Tempo total:** 150.2s.

- **Observação:** Bom desempenho: perfeito na Redação 1; na Redação 2 foi pesado somente em C4. Custo baixo, mas saída muito longa e tempo maior que alternativas similares.


### qwen3.6-plus

- **Acertos gerais:** 9/10.

- **Erro absoluto total:** 40 pontos.

- **Perfil:** generoso demais.

- **Custo total:** $0.022910.

- **Tempo total:** 198.1s.

- **Observação:** Mais consistente no critério por competência. Perfeito na Redação 1; na Redação 2 errou só C1 por generosidade. Mantém C2, C3, C4 e C5 bem alinhadas.


### glm-5.1

- **Acertos gerais:** 8/10.

- **Erro absoluto total:** 80 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.031997.

- **Tempo total:** 232.2s.

- **Observação:** Perfeito na Redação 1, mas pesado na Redação 2 em C3 e C4. Custo intermediário e tempo elevado.


### gemini-3.1-pro-preview

- **Acertos gerais:** 8/10.

- **Erro absoluto total:** 80 pontos.

- **Perfil:** desconto deslocado / compensado.

- **Custo total:** $0.078334.

- **Tempo total:** 47.4s.

- **Observação:** Muito bom no conjunto, mas na Redação 2 fez desconto deslocado: acertou C1 e C4/C5, foi generoso em C2 e pesado em C3. O total ficou correto, mas por compensação.


### gpt-chat-latest

- **Acertos gerais:** 8/10.

- **Erro absoluto total:** 80 pontos.

- **Perfil:** generoso demais.

- **Custo total:** $0.080360.

- **Tempo total:** 16.2s.

- **Observação:** Perfeito na Redação 1, mas excessivamente generoso na Redação 2: deu 1000 quando o esperado era desconto em C1 e C2. Bom para reconhecer redação excelente; fraco para penalizar nuance.


### deepseek-v4-pro

- **Acertos gerais:** 7/10.

- **Erro absoluto total:** 120 pontos.

- **Perfil:** tende a pesado, com deslocamentos.

- **Custo total:** $0.013114.

- **Tempo total:** 489.8s.

- **Observação:** Tem boa leitura crítica, mas desloca descontos. Na Redação 1 foi pesado em C1; na Redação 2 foi generoso em C1 e pesado em C3. Acerta partes, mas não é estável por competência.


### kimi-k2.6

- **Acertos gerais:** 7/10.

- **Erro absoluto total:** 120 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.060142.

- **Tempo total:** 426.2s.

- **Observação:** Pesado demais e lento. Na Redação 1 descontou C1 indevidamente; na Redação 2 descontou C3 e C4 indevidamente. Custo e tempo altos.


### claude-opus-4.7

- **Acertos gerais:** 7/10.

- **Erro absoluto total:** 120 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.113435.

- **Tempo total:** 33.7s.

- **Observação:** Importante: foi perfeito na Redação 1, mas na Redação 2 ficou pesado demais em C3/C4/C5. Ele detectou C1 e C2 corretamente, mas derrubou competências que deveriam permanecer em 200.


### gpt-5.4-nano

- **Acertos gerais:** 5/10.

- **Erro absoluto total:** 200 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.006706.

- **Tempo total:** 34.7s.

- **Observação:** Pesado demais nas duas redações. Descontou indevidamente C2/C3/C4 na Redação 1 e C3/C4 na Redação 2. Não parece calibrado para nota alta.


### mimo-v2.5-pro

- **Acertos gerais:** 3/10.

- **Erro absoluto total:** 280 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.041226.

- **Tempo total:** 199.0s.

- **Observação:** Pesado demais. Na Redação 1 descontou C2/C3/C4/C5; na Redação 2 descontou C3/C4/C5. Apesar de reconhecer pontos positivos, pontua abaixo do esperado.


### claude-3.5-haiku

- **Acertos gerais:** 2/10.

- **Erro absoluto total:** 320 pontos.

- **Perfil:** pesado demais.

- **Custo total:** $0.010276.

- **Tempo total:** 23.2s.

- **Observação:** Pesado demais de forma sistemática. Descontou tudo na Redação 1 e também C3/C4/C5 na Redação 2. O padrão é conservador demais para avaliação ENEM.


## 5. Conclusões

### Melhor modelo geral

**qwen3.6-plus** é o melhor no conjunto das duas redações, porque:
- acertou 9 de 10 competências;
- foi perfeito na Redação 1;
- na Redação 2 errou apenas C1, sendo generoso;
- preservou corretamente C2, C3, C4 e C5 na Redação 2.

### Melhor custo-benefício

Considerando qualidade, custo e tempo, os melhores candidatos são:

1. **gemini-3.1-flash-lite** — muito barato, muito rápido e errou apenas C3 na Redação 2.
2. **deepseek-v4-flash** — muito barato e errou apenas C3 na Redação 2.
3. **grok-4.1-fast** — barato e errou apenas C4 na Redação 2.
4. **qwen3.6-plus** — melhor qualidade geral, mas mais caro e mais lento que os modelos flash/fast.

### Modelos problemáticos

- **claude-3.5-haiku**: pesado demais em quase tudo.
- **mimo-v2.5-pro**: pesado demais e inconsistente.
- **gpt-5.4-nano**: desconta competências indevidamente, especialmente C3 e C4.
- **claude-opus-4.7**: apesar de forte na Redação 1, foi pesado demais na Redação 2, derrubando C3, C4 e C5.

### Ponto mais importante para o vídeo

A Redação 2 é a melhor para mostrar divergência entre IAs. Ela exige uma leitura fina:
- descontar C1 por desvios formais;
- descontar C2 por repertório de bolso;
- **não descontar C3, C4 e C5**.

Modelos que acertam a nota final, mas deslocam o desconto, não devem ser tratados como bons avaliadores. Em correção ENEM, a competência errada importa tanto quanto o total final.
