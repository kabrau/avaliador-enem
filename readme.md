# Avaliador ENEM — Comparação de LLMs corrigindo redações do ENEM

Projeto que coloca múltiplas IAs para corrigir a mesma redação do ENEM seguindo a Matriz de Referência oficial do INEP, e compara os resultados.

A pergunta de fundo: **as IAs corrigem como os avaliadores humanos do INEP?**

## Experimente online

Estudantes e pesquisadores podem avaliar suas próprias redações diretamente pelo site, sem precisar instalar nada:

**[avaliador-enem.marcelocabral.com.br](https://avaliador-enem.marcelocabral.com.br/)**

O site usa o mesmo algoritmo e prompt deste repositório.

## Por que isso importa

Estudantes estão usando IA para revisar redações de vestibular há pelo menos dois anos. Mas ninguém sabe direito se essas correções são confiáveis — cada modelo tem um "viés" diferente: alguns são duros demais, outros mole demais, alguns inventam regras, outros não detectam problemas reais que um avaliador humano pegaria.

Este projeto não responde a pergunta de forma definitiva, mas dá uma resposta empírica reproduzível para uma redação específica: roda as IAs configuradas com o mesmo prompt baseado nos critérios oficiais do INEP e mostra onde elas concordam e onde discordam.

## Resultados

A comparação completa com 15 modelos está em **[avaliacao.md](avaliacao.md)**: ranking geral, análise por redação, desempenho por competência e observações individuais.

Resumo rápido: os modelos que chegaram mais perto do gabarito foram **gemini-3.1-flash-lite**, **deepseek-v4-flash** e **grok-4.1-fast** — baratos, rápidos e com apenas um desconto errado nas duas redações. O **claude-3.5-haiku** foi o mais pesado, descontando tudo inclusive onde não devia.

## Como funciona

O fluxo é simples:

1. Você coloca uma redação num arquivo `.txt`
2. O script manda essa redação para os modelos configurados via OpenRouter
3. Cada modelo retorna um JSON com nota de cada uma das 5 competências, justificativa, e detecções específicas (ex: detectou "repertório de bolso"?)
4. O script monta uma tabela comparativa e aplica o critério oficial do INEP para discrepância

### O critério oficial de discrepância

Segundo a Cartilha do Participante 2025, duas correções são consideradas discrepantes quando:

- diferem em mais de 100 pontos no total, **ou**
- diferem em mais de 80 pontos em qualquer uma das 5 competências

Quando isso acontece entre dois avaliadores humanos, uma terceira pessoa é chamada para corrigir. O script aplica o mesmo critério entre as IAs — se a discrepância passa do limite, ele avisa: "Pelo critério INEP precisaria de 3º avaliador."

## Os 5 critérios avaliados (resumo)

O ENEM avalia em 5 competências, cada uma valendo de 0 a 200 pontos em escala discreta (0, 40, 80, 120, 160, 200). Soma das 5 = nota final (0 a 1000).

**Competência 1 — Norma culta.** Ortografia, acentuação, pontuação, concordância, regência, crase. Erros de português caem aqui.

**Competência 2 — Compreensão do tema + estrutura dissertativo-argumentativa + repertório sociocultural.** É a competência mais "rica" e onde as IAs mais divergem entre si. A Cartilha 2025 reforçou um conceito chave: o **repertório de bolso** — referências decoradas e genéricas (citar Hannah Arendt ou Bauman como nome de impacto, sem articular ao tema) é avaliado negativamente. O prompt do projeto força a IA a sinalizar quando detecta isso.

**Competência 3 — Argumentação e projeto de texto.** Avalia se o texto tem um plano argumentativo coerente e se demonstra autoria, ou se apenas repete os textos motivadores.

**Competência 4 — Coesão.** Conectivos, referenciação, articulação entre parágrafos. Não basta ter muito conectivo — eles precisam estabelecer relações lógicas adequadas.

**Competência 5 — Proposta de intervenção.** Precisa ter os 5 elementos: agente, ação, meio, finalidade e detalhamento. Tem que respeitar os direitos humanos (caso contrário, zera essa competência).

## Estrutura do projeto

```
Avaliador-Enem/
├── enem_compare.py          # script principal
├── prompt_inep_2025.txt     # prompt do sistema, baseado na Cartilha INEP 2025
├── avaliacao.md             # resultados da comparação entre os modelos testados
├── redacoes_teste.txt       # textos completos das redações + comentários do INEP
├── a_redacao_no_enem_2025_cartilha_do_participante.pdf  # Cartilha oficial INEP 2025
├── requirements.txt         # dependências
├── .env                     # sua API key (não comitar!)
├── redacoes/
│   ├── redacao1.txt         # redação Ana Clara Pereira (Cartilha 2025)
│   └── redacao2.txt         # redação Camila Oliveira Costa (Cartilha 2025)
└── resultados/              # gerado automaticamente
    ├── geral_TIMESTAMP.csv
    └── geral_TIMESTAMP.json
```

Arquivos de referência:

- **[prompt_inep_2025.txt](prompt_inep_2025.txt)** — o system prompt completo enviado a todos os modelos. Reproduz os critérios da Matriz de Referência INEP com as definições exatas de cada faixa de nota por competência, incluindo o conceito de repertório de bolso reforçado na Cartilha 2025.
- **[avaliacao.md](avaliacao.md)** — análise comparativa dos 15 modelos testados. Mostra ranking geral, desempenho por redação, erros por competência e observações individuais por modelo.
- **[redacoes_teste.txt](redacoes_teste.txt)** — textos completos das duas redações usadas nos testes, com o tema ENEM 2024, os textos motivadores e os comentários qualitativos do avaliador oficial do INEP.
- **[a_redacao_no_enem_2025_cartilha_do_participante.pdf](a_redacao_no_enem_2025_cartilha_do_participante.pdf)** — Cartilha do Participante INEP 2025. Documento público do MEC que detalha os critérios de avaliação e publica exemplos comentados de redações reais do ENEM 2024.

## Instalação

Precisa de Python 3.10 ou superior.

```bash
uv venv
uv pip install -r requirements.txt
```

Crie uma conta em [openrouter.ai](https://openrouter.ai), gere uma API key e coloque num arquivo `.env`:

```
OPENROUTER_API_KEY=sk-or-v1-...sua-chave-aqui
```

## Uso

```bash
source .venv/bin/activate
```

Para corrigir a redação 1:

```bash
python enem_compare.py
```

Para uma redação diferente:

```bash
python enem_compare.py --redacao 2
```

Para adicionar suas próprias redações, basta criar um arquivo `redacao3.txt` (ou o número que quiser) dentro da pasta `redacoes/` e rodar com `--redacao 3`.

## O que aparece na tela

Três coisas, em ordem:

**1. Tabela comparativa** com as notas de cada IA por competência, nota final e tempo de resposta.

**2. Aviso de discrepância** se alguma IA divergir das outras pelo critério oficial do INEP. Quando isso acontece, o script mostra exatamente quais modelos discordaram e em quanto.

**3. Detalhes por modelo** com a justificativa que cada IA deu para cada competência. É aqui que você descobre se uma IA detectou repertório de bolso, se identificou problemas de pontuação específicos, se viu a proposta de intervenção como completa ou incompleta.

No fim, dois arquivos são salvos em `resultados/`: um CSV com as notas (fácil de jogar numa planilha) e um JSON com tudo (justificativas, comentários gerais, dados brutos).


## Modelos utilizados

A lista de modelos fica no topo de `enem_compare.py`:

```python
MODELS = [
    "deepseek/deepseek-v4-flash",
    "minimax/minimax-m2.7",
]
```

Para usar outros modelos, basta editar essa lista com os IDs do [openrouter.ai/models](https://openrouter.ai/models). O script trata erros de modelo individualmente — se um falhar, os outros continuam.

## Custo aproximado

Cada redação corrigida consome cerca de 2.500 tokens de saída por modelo. O custo total por rodada depende da combinação de modelos — os mais caros (GPT-4o, Claude Opus) ficam em torno de US$ 0,05–0,15 por rodada; os mais baratos (DeepSeek, modelos flash) ficam abaixo de US$ 0,01.

## Sobre as redações de teste

As duas redações que vêm no projeto são reais, retiradas da **[Cartilha do Participante INEP 2025](a_redacao_no_enem_2025_cartilha_do_participante.pdf)**, que publica anualmente exemplos comentados de redações que tiraram notas altas no exame anterior. Elas foram escritas por estudantes do ENEM 2024 e correspondem ao tema "Desafios para a valorização da herança africana no Brasil".

Os textos completos das redações, com os textos motivadores e os comentários do avaliador oficial, estão em **[redacoes_teste.txt](redacoes_teste.txt)**.

A Cartilha do INEP **não publica as notas numéricas** dessas redações — só comentários qualitativos do avaliador oficial. Por isso o projeto não compara as IAs contra um "gabarito numérico", mas entre si — e contra os comentários qualitativos do INEP, que ficam para análise manual.

A redação 2 (Camila Oliveira Costa) é especialmente interessante porque abre com uma referência a Hannah Arendt e a "Banalidade do Mal" sem aprofundar — o que o INEP classificou como **repertório de bolso**. Ver como cada IA reage a essa abertura é o teste mais revelador do projeto.

## Limitações

Algumas coisas que o projeto **não** faz e é importante saber:

- Não é um corretor oficial. As IAs têm vieses, e mesmo com prompt detalhado seguem dando notas inconsistentes em casos limítrofes.
- Não substitui um professor. Use como uma segunda opinião para revisão, nunca como veredito.
- A temperatura dos modelos está em 0.2 para estabilizar. Mesmo assim, rodar duas vezes pode dar notas levemente diferentes — isso reflete a natureza estocástica dos LLMs.
- O prompt foi construído a partir da Cartilha INEP 2025. Se a Cartilha 2026 mudar critérios, vale revisar.

## Reproduzindo os resultados

Para reproduzir um resultado específico, basta guardar o `geral_TIMESTAMP.json` que o script gera. Ele contém a redação avaliada, o tema, e a resposta integral de cada IA. Com isso e o [prompt_inep_2025.txt](prompt_inep_2025.txt), qualquer pessoa pode auditar exatamente o que aconteceu.

## Licença

Código pessoal, use livremente. As redações em `redacoes/` são públicas, retiradas da Cartilha do INEP, que é distribuída sob Creative Commons.

A Matriz de Referência reproduzida no `prompt_inep_2025.txt` é também documento público do MEC/INEP.
