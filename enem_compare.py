"""
ENEM Essay Grader Comparison — versão Cartilha INEP 2025
=========================================================
Compara como diferentes LLMs corrigem a mesma redação do ENEM seguindo
a Matriz de Referência oficial do INEP (Cartilha 2025).

Diferenças desta versão:
- Prompt baseado nos critérios oficiais 2025, incluindo o conceito
  novo de "repertório de bolso".
- Em vez de comparar contra um gabarito numérico (a cartilha do INEP
  não publica notas por competência), o script destaca DIVERGÊNCIAS
  ENTRE AS IAs — que é o que vira conteúdo de vídeo.
- Marca discrepâncias usando o critério oficial do INEP:
    * diferença > 80 pontos em uma competência, ou
    * diferença > 100 pontos no total
  Isso é ouro pra thumbnail: "IA X discordaria 3x da IA Y".

Setup:
    pip install -r requirements.txt
    Crie um .env com: OPENROUTER_API_KEY=sk-or-...

Uso:
    python enem_compare.py                   # roda a redação default
    python enem_compare.py --redacao 2       # roda a redação 2

A pasta `redacoes/` deve ter arquivos `redacao1.txt`, `redacao2.txt` etc.
"""

import argparse
import json
import os
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.error import URLError
from urllib.request import Request, urlopen

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

# ====================================================================
# CONFIGURAÇÃO
# ====================================================================

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise SystemExit(
        "❌ Defina OPENROUTER_API_KEY no .env ou variável de ambiente."
    )

# Confira IDs em https://openrouter.ai/models antes de rodar
MODELS = [
    "google/gemini-3.1-pro-preview",
    "google/gemini-3.1-flash-lite",
    "google/gemma-4-31b-it",
    "openai/gpt-chat-latest",
    "openai/gpt-5.4-nano",
    "anthropic/claude-3.5-haiku",
    "anthropic/claude-opus-4.7",
    "deepseek/deepseek-v4-pro",
    "deepseek/deepseek-v4-flash",
    "moonshotai/kimi-k2.6",
    "x-ai/grok-4.1-fast",
    "z-ai/glm-5.1",
    "qwen/qwen3.6-plus",
    "xiaomi/mimo-v2.5-pro",
    "tencent/hy3-preview"
]

# Alvos esperados para a avaliacao geral.
# A Cartilha do INEP nao publica nota numerica; ajuste aqui se quiser
# usar outro alvo para a redacao 2.
NOTA_ESPERADA = {
    1: 1000,
    2: 920,
}

OUTPUT_DIR = Path("resultados")
OUTPUT_DIR.mkdir(exist_ok=True)
PROMPT_FILE = Path("prompt_inep_2025.txt")
REDACOES_DIR = Path("redacoes")

console = Console()
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

# ====================================================================
# TEMA E TEXTOS MOTIVADORES (ENEM 2024)
# ====================================================================

TEMA = "Desafios para a valorização da herança africana no Brasil"

CONTEXTO_PROPOSTA = """\
Tema: Desafios para a valorização da herança africana no Brasil.

Textos motivadores resumidos:
- TEXTO I: definição antropológica de "herança" como legado cultural
  transmitido entre gerações.
- TEXTO II: crítica à folclorização das culturas africanas e
  afro-brasileiras, que as confina em estereótipos.
- TEXTO III: obra "Ainda a lamentar" de Rosana Paulino, com provérbio
  africano sobre olhar para trás para saber de onde se vem.
- TEXTO IV: reportagem sobre os 20 anos da obrigatoriedade do ensino
  de história e cultura afro-brasileira nas escolas.
- TEXTO V: samba-enredo da Mangueira "Histórias para ninar gente
  grande" (2019), questionando a versão oficial da história brasileira.
- TEXTO VI: foto de alunos observando grafite de Zumbi dos Palmares.

Atenção especial para:
- Tema completo exige TODOS os elementos: Desafios + Valorização +
  Herança africana + Brasil.
- Faltar qualquer um desses configura tangenciamento (limita C2, C3 e
  C5 a no máximo 40 pontos).
"""

# ====================================================================
# FUNÇÕES
# ====================================================================

@dataclass
class ResultadoModelo:
    modelo: str
    sucesso: bool
    tempo_segundos: float
    correcao: dict[str, Any] = field(default_factory=dict)
    erro: str = ""
    raw_response: str = ""
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    custo_usd: float | None = None


@dataclass
class ResultadoRedacao:
    numero: int
    titulo: str
    redacao: str
    resultados: list[ResultadoModelo]
    df: pd.DataFrame


@dataclass
class PrecoModelo:
    prompt_por_token: float = 0.0
    completion_por_token: float = 0.0
    request: float = 0.0


def buscar_precos_modelos() -> dict[str, PrecoModelo]:
    """
    Busca preços atuais dos modelos no OpenRouter.
    A API retorna preços em USD por token; a UI do OpenRouter costuma mostrar
    esses valores normalizados por 1M de tokens.
    """
    req = Request(
        "https://openrouter.ai/api/v1/models",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Accept": "application/json",
        },
    )
    try:
        with urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except (OSError, URLError, json.JSONDecodeError) as e:
        console.print(
            f"[yellow]⚠️  Não consegui buscar preços no OpenRouter: {e}[/yellow]"
        )
        return {}

    precos: dict[str, PrecoModelo] = {}
    for item in payload.get("data", []):
        model_id = item.get("id")
        pricing = item.get("pricing") or {}
        if not model_id:
            continue
        try:
            precos[model_id] = PrecoModelo(
                prompt_por_token=float(pricing.get("prompt") or 0),
                completion_por_token=float(pricing.get("completion") or 0),
                request=float(pricing.get("request") or 0),
            )
        except (TypeError, ValueError):
            continue
    return precos


def extrair_usage(response: Any) -> tuple[int, int, int]:
    usage = getattr(response, "usage", None)
    if not usage:
        return 0, 0, 0
    prompt_tokens = int(getattr(usage, "prompt_tokens", 0) or 0)
    completion_tokens = int(getattr(usage, "completion_tokens", 0) or 0)
    total_tokens = int(getattr(usage, "total_tokens", 0) or 0)
    if not total_tokens:
        total_tokens = prompt_tokens + completion_tokens
    return prompt_tokens, completion_tokens, total_tokens


def calcular_custo_usd(
    modelo: str,
    prompt_tokens: int,
    completion_tokens: int,
    precos: dict[str, PrecoModelo],
) -> float | None:
    preco = precos.get(modelo)
    if not preco:
        return None
    return (
        preco.request
        + prompt_tokens * preco.prompt_por_token
        + completion_tokens * preco.completion_por_token
    )


def formatar_custo(custo: float | None) -> str:
    if custo is None:
        return "—"
    if custo == 0:
        return "$0.000000"
    if custo < 0.000001:
        return f"${custo:.8f}"
    return f"${custo:.6f}"


def carregar_prompt() -> str:
    if not PROMPT_FILE.exists():
        raise SystemExit(
            f"❌ Arquivo {PROMPT_FILE} não encontrado. "
            "Coloque o prompt_inep_2025.txt na mesma pasta."
        )
    return PROMPT_FILE.read_text(encoding="utf-8")


def carregar_redacao(numero: int) -> tuple[str, str]:
    arq = REDACOES_DIR / f"redacao{numero}.txt"
    if not arq.exists():
        raise SystemExit(
            f"❌ {arq} não encontrado. Crie a pasta redacoes/ com "
            "redacao1.txt, redacao2.txt etc. Use redacoes_teste.txt "
            "como referência."
        )
    texto = arq.read_text(encoding="utf-8").strip()
    titulo = f"redacao{numero}"
    return titulo, texto


def limpar_json(texto: str) -> str:
    texto = texto.strip()
    if texto.startswith("```"):
        linhas = texto.split("\n")
        texto = "\n".join(linhas[1:])
        if texto.rstrip().endswith("```"):
            texto = texto.rstrip()[:-3]
    return texto.strip()


def avaliar_redacao(
    modelo: str,
    prompt_sistema: str,
    redacao: str,
    precos: dict[str, PrecoModelo],
) -> ResultadoModelo:
    inicio = time.time()
    raw = ""
    user_msg = (
        f"{CONTEXTO_PROPOSTA}\n\n"
        f"REDAÇÃO DO CANDIDATO:\n{redacao}\n\n"
        "Avalie a redação acima seguindo as regras dadas. Retorne apenas "
        "o JSON, sem texto antes ou depois."
    )
    try:
        try:
            response = client.chat.completions.create(
                model=modelo,
                messages=[
                    {"role": "system", "content": prompt_sistema},
                    {"role": "user", "content": user_msg},
                ],
                temperature=0.2,
                max_tokens=15000,
                extra_headers={
                    # Personalize se quiser, ou deixe vazio
                    # "HTTP-Referer": "https://seusite.com",  # Opcional
                    # "X-OpenRouter-Title": "Avaliador-Enem", # Opcional
                },
                extra_body={"reasoning": {"enabled": True}},
            )
        except Exception as e:
            # Se der erro, tenta sem o reasoning
            response = client.chat.completions.create(
                model=modelo,
                messages=[
                    {"role": "system", "content": prompt_sistema},
                    {"role": "user", "content": user_msg},
                ],
                temperature=0.2,
                max_tokens=15000,
                extra_headers={
                    # Personalize se quiser, ou deixe vazio
                    # "HTTP-Referer": "https://seusite.com",  # Opcional
                    # "X-OpenRouter-Title": "Avaliador-Enem", # Opcional
                },
            )
        elapsed = time.time() - inicio
        prompt_tokens, completion_tokens, total_tokens = extrair_usage(response)
        custo_usd = calcular_custo_usd(
            modelo, prompt_tokens, completion_tokens, precos
        )
        finish_reason = response.choices[0].finish_reason
        raw = response.choices[0].message.content or ""
        if not raw:
            raise ValueError(f"Resposta vazia (finish_reason={finish_reason!r})")
        # Se a resposta foi cortada, avise no erro e mostre a resposta bruta
        if finish_reason == "length":
            return ResultadoModelo(
                modelo=modelo,
                sucesso=False,
                tempo_segundos=elapsed,
                erro="Resposta cortada pelo modelo (finish_reason='length'). Veja a resposta bruta abaixo.",
                raw_response=raw,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                custo_usd=custo_usd,
            )
        try:
            correcao = json.loads(limpar_json(raw))
            return ResultadoModelo(
                modelo=modelo,
                sucesso=True,
                tempo_segundos=elapsed,
                correcao=correcao,
                raw_response=raw,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                custo_usd=custo_usd,
            )
        except json.JSONDecodeError as e:
            return ResultadoModelo(
                modelo=modelo,
                sucesso=False,
                tempo_segundos=elapsed,
                erro=f"JSON inválido: {e}. Veja a resposta bruta abaixo.",
                raw_response=raw,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                custo_usd=custo_usd,
            )
    except Exception as e:
        return ResultadoModelo(
            modelo=modelo,
            sucesso=False,
            tempo_segundos=time.time() - inicio,
            erro=str(e),
            raw_response=raw,
        )


def construir_dataframe(resultados: list[ResultadoModelo]) -> pd.DataFrame:
    linhas = []
    for r in resultados:
        nome_curto = r.modelo.split("/")[-1]
        if r.sucesso:
            c = r.correcao
            linhas.append({
                "modelo": nome_curto,
                "C1": c["competencia_1"]["nota"],
                "C2": c["competencia_2"]["nota"],
                "C3": c["competencia_3"]["nota"],
                "C4": c["competencia_4"]["nota"],
                "C5": c["competencia_5"]["nota"],
                "Final": c["nota_final"],
                "Tempo (s)": round(r.tempo_segundos, 1),
                "Tokens entrada": r.prompt_tokens,
                "Tokens saída": r.completion_tokens,
                "Tokens total": r.total_tokens,
                "Custo US$": (
                    round(r.custo_usd, 8) if r.custo_usd is not None else "—"
                ),
            })
        else:
            linhas.append({
                "modelo": nome_curto,
                "C1": "—", "C2": "—", "C3": "—", "C4": "—", "C5": "—",
                "Final": "ERRO", "Tempo (s)": round(r.tempo_segundos, 1),
                "Tokens entrada": r.prompt_tokens,
                "Tokens saída": r.completion_tokens,
                "Tokens total": r.total_tokens,
                "Custo US$": (
                    round(r.custo_usd, 8) if r.custo_usd is not None else "—"
                ),
            })
    return pd.DataFrame(linhas)


def construir_dataframe_geral(
    resultados_redacoes: list[ResultadoRedacao],
) -> pd.DataFrame:
    linhas = []
    for modelo in MODELS:
        nome_curto = modelo.split("/")[-1]
        linha: dict[str, Any] = {
            "modelo": nome_curto,
            "Redações OK": 0,
            "Erro médio": "—",
            "Maior erro": "—",
            "Tokens total": 0,
            "Custo US$": "—",
        }
        erros: list[int] = []
        custos: list[float] = []

        for rr in resultados_redacoes:
            esperado = NOTA_ESPERADA.get(rr.numero)
            resultado = next((r for r in rr.resultados if r.modelo == modelo), None)
            sufixo = f"R{rr.numero}"
            nota_col = (
                f"{sufixo}/{esperado}" if esperado is not None else sufixo
            )
            erro_col = f"Δ{sufixo}"

            if not resultado:
                linha[nota_col] = "—"
                linha[erro_col] = "—"
                continue

            linha["Tokens total"] += resultado.total_tokens
            if resultado.custo_usd is not None:
                custos.append(resultado.custo_usd)

            if not resultado.sucesso:
                linha[nota_col] = "ERRO"
                linha[erro_col] = "—"
                continue

            nota = int(resultado.correcao["nota_final"])
            linha[nota_col] = nota
            linha["Redações OK"] += 1
            if esperado is None:
                linha[erro_col] = "—"
            else:
                erro = abs(nota - esperado)
                erros.append(erro)
                linha[erro_col] = erro

        if erros:
            linha["Erro médio"] = round(sum(erros) / len(erros), 1)
            linha["Maior erro"] = max(erros)
        if custos:
            linha["Custo US$"] = round(sum(custos), 8)
        linhas.append(linha)

    df = pd.DataFrame(linhas)
    if "Erro médio" in df:
        df["_sort_erro"] = df["Erro médio"].apply(
            lambda v: float(v) if v != "—" else float("inf")
        )
        df["_sort_maior_erro"] = df["Maior erro"].apply(
            lambda v: float(v) if v != "—" else float("inf")
        )
        df = df.sort_values(
            by=["_sort_erro", "_sort_maior_erro", "modelo"],
            ascending=[True, True, True],
        ).drop(columns=["_sort_erro", "_sort_maior_erro"])
    return df.reset_index(drop=True)


def detectar_discrepancias(df: pd.DataFrame) -> list[str]:
    """
    Aplica os critérios oficiais do INEP:
    - >80 pontos de diferença em uma competência
    - >100 pontos de diferença no total
    """
    avisos = []
    df_ok = df[df["Final"] != "ERRO"].copy()
    if len(df_ok) < 2:
        return avisos

    for col in ["C1", "C2", "C3", "C4", "C5"]:
        valores = df_ok[col].astype(int)
        diff = valores.max() - valores.min()
        if diff > 80:
            modelo_alto = df_ok.loc[valores.idxmax(), "modelo"]
            modelo_baixo = df_ok.loc[valores.idxmin(), "modelo"]
            avisos.append(
                f"⚠️  {col}: discrepância de {diff} pts "
                f"({modelo_alto}={valores.max()} vs "
                f"{modelo_baixo}={valores.min()}). "
                "Pelo critério INEP precisaria de 3º avaliador."
            )

    finais = df_ok["Final"].astype(int)
    diff_total = finais.max() - finais.min()
    if diff_total > 100:
        modelo_alto = df_ok.loc[finais.idxmax(), "modelo"]
        modelo_baixo = df_ok.loc[finais.idxmin(), "modelo"]
        avisos.append(
            f"⚠️  NOTA FINAL: discrepância de {diff_total} pts "
            f"({modelo_alto}={finais.max()} vs "
            f"{modelo_baixo}={finais.min()}). "
            "Pelo critério INEP precisaria de 3º avaliador."
        )
    return avisos


def imprimir_tabela(df: pd.DataFrame) -> None:
    table = Table(title="🎓 Comparação ENEM — notas por modelo")
    table.add_column("Modelo", style="cyan", no_wrap=False)
    for col in [
        "C1",
        "C2",
        "C3",
        "C4",
        "C5",
        "Final",
        "Tempo (s)",
        "Tokens entrada",
        "Tokens saída",
        "Tokens total",
        "Custo US$",
    ]:
        table.add_column(col, justify="center")
    for _, row in df.iterrows():
        table.add_row(
            row["modelo"],
            str(row["C1"]), str(row["C2"]), str(row["C3"]),
            str(row["C4"]), str(row["C5"]),
            str(row["Final"]), str(row["Tempo (s)"]),
            str(row["Tokens entrada"]),
            str(row["Tokens saída"]),
            str(row["Tokens total"]),
            formatar_custo(
                float(row["Custo US$"]) if row["Custo US$"] != "—" else None
            ),
        )
    console.print(table)


def imprimir_tabela_geral(df: pd.DataFrame) -> None:
    table = Table(title="📊 Avaliação geral dos modelos")
    table.add_column("Modelo", style="cyan", no_wrap=False)
    for col in df.columns:
        if col == "modelo":
            continue
        table.add_column(col, justify="center")

    for _, row in df.iterrows():
        valores = []
        for col in df.columns:
            if col == "modelo":
                continue
            valor = row[col]
            if col == "Custo US$":
                valor = formatar_custo(float(valor) if valor != "—" else None)
            valores.append(str(valor))
        table.add_row(row["modelo"], *valores)
    console.print(table)


def imprimir_detalhes(resultados: list[ResultadoModelo]) -> None:
    for r in resultados:
        if not r.sucesso:
            console.rule(f"[bold red]{r.modelo} — FALHOU")
            console.print(f"[red]{r.erro}[/red]")
            if r.raw_response:
                console.print(f"\n[dim]Resposta bruta:\n{r.raw_response}[/dim]")
            continue
        console.rule(f"[bold cyan]{r.modelo}")
        console.print(
            "[dim]Uso: "
            f"{r.prompt_tokens} entrada + {r.completion_tokens} saída = "
            f"{r.total_tokens} tokens | Custo: {formatar_custo(r.custo_usd)}"
            "[/dim]"
        )
        c = r.correcao
        for i in range(1, 6):
            comp = c[f"competencia_{i}"]
            console.print(
                f"[bold]C{i}[/] [yellow]({comp['nota']})[/yellow]: "
                f"{comp['justificativa']}"
            )

        # Destaque especial para C2: detector de repertório de bolso
        c2 = c["competencia_2"]
        if c2.get("repertorio_de_bolso_detectado"):
            console.print(
                "[red]🎯 Esta IA detectou repertório de bolso.[/red]"
            )
        if c2.get("repertorios_citados"):
            console.print(
                f"[dim]Repertórios citados na redação: "
                f"{', '.join(c2['repertorios_citados'])}[/dim]"
            )

        console.print(
            f"\n[italic dim]{c.get('comentario_geral', '')}[/italic dim]\n"
        )


def imprimir_discrepancias(avisos: list[str]) -> None:
    if not avisos:
        console.print(
            "[green]✓ Nenhuma discrepância pelo critério INEP. "
            "As IAs concordam.[/green]\n"
        )
        return
    console.rule("[bold yellow]🚨 Discrepâncias (critério INEP)")
    for aviso in avisos:
        console.print(aviso)
    console.print()


def salvar_resultados(
    titulo: str,
    redacao: str,
    resultados: list[ResultadoModelo],
    df: pd.DataFrame,
) -> None:
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    csv_path = OUTPUT_DIR / f"{titulo}_{timestamp}.csv"
    json_path = OUTPUT_DIR / f"{titulo}_{timestamp}.json"

    df.to_csv(csv_path, index=False)

    detalhes = {
        "tema": TEMA,
        "titulo": titulo,
        "redacao": redacao,
        "resultados": [
            {
                "modelo": r.modelo,
                "sucesso": r.sucesso,
                "tempo_segundos": r.tempo_segundos,
                "correcao": r.correcao,
                "erro": r.erro,
                "raw_response": r.raw_response,
                "usage": {
                    "prompt_tokens": r.prompt_tokens,
                    "completion_tokens": r.completion_tokens,
                    "total_tokens": r.total_tokens,
                },
                "custo_usd": r.custo_usd,
            }
            for r in resultados
        ],
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(detalhes, f, ensure_ascii=False, indent=2)

    console.print(f"\n[green]✓[/] CSV: {csv_path}")
    console.print(f"[green]✓[/] JSON: {json_path}")


def salvar_resultado_geral(
    resultados_redacoes: list[ResultadoRedacao],
    df_geral: pd.DataFrame,
) -> None:
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    csv_path = OUTPUT_DIR / f"geral_{timestamp}.csv"
    json_path = OUTPUT_DIR / f"geral_{timestamp}.json"

    df_geral.to_csv(csv_path, index=False)

    detalhes = {
        "tema": TEMA,
        "nota_esperada": NOTA_ESPERADA,
        "redacoes": [
            {
                "numero": rr.numero,
                "titulo": rr.titulo,
                "redacao": rr.redacao,
                "resultados": [
                    {
                        "modelo": r.modelo,
                        "sucesso": r.sucesso,
                        "tempo_segundos": r.tempo_segundos,
                        "correcao": r.correcao,
                        "erro": r.erro,
                        "raw_response": r.raw_response,
                        "usage": {
                            "prompt_tokens": r.prompt_tokens,
                            "completion_tokens": r.completion_tokens,
                            "total_tokens": r.total_tokens,
                        },
                        "custo_usd": r.custo_usd,
                    }
                    for r in rr.resultados
                ],
            }
            for rr in resultados_redacoes
        ],
        "avaliacao_geral": df_geral.to_dict(orient="records"),
    }
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(detalhes, f, ensure_ascii=False, indent=2)

    console.print(f"\n[green]✓[/] CSV geral: {csv_path}")
    console.print(f"[green]✓[/] JSON geral: {json_path}")


# ====================================================================
# MAIN
# ====================================================================

def executar_redacao(
    numero: int,
    prompt_sistema: str,
    precos: dict[str, PrecoModelo],
) -> ResultadoRedacao:
    titulo, redacao = carregar_redacao(numero)

    console.rule(f"[bold magenta]{titulo} — Tema: {TEMA}")
    console.print(f"🤖 Modelos: {len(MODELS)}")
    console.print(f"📝 {len(redacao)} caracteres de redação")
    esperado = NOTA_ESPERADA.get(numero)
    if esperado is not None:
        console.print(f"🎯 Nota esperada para avaliação geral: {esperado}\n")
    else:
        console.print("[yellow]🎯 Sem nota esperada configurada.[/yellow]\n")

    resultados: list[ResultadoModelo] = []

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        for modelo in MODELS:
            task = progress.add_task(f"Avaliando com {modelo}...", total=None)
            r = avaliar_redacao(modelo, prompt_sistema, redacao, precos)
            resultados.append(r)
            status = "✓" if r.sucesso else "✗"
            cor = "green" if r.sucesso else "red"
            progress.update(
                task,
                description=(
                    f"[{cor}]{status}[/] {modelo} ({r.tempo_segundos:.1f}s, "
                    f"{r.total_tokens} tokens, {formatar_custo(r.custo_usd)})"
                ),
            )
            progress.stop_task(task)

    console.print()
    df = construir_dataframe(resultados)
    imprimir_tabela(df)
    custos_conhecidos = [r.custo_usd for r in resultados if r.custo_usd is not None]
    custo_total = sum(custos_conhecidos) if custos_conhecidos else None
    tokens_total = sum(r.total_tokens for r in resultados)
    console.print(
        f"[bold]Total {titulo}:[/] {tokens_total} tokens | "
        f"Custo estimado: {formatar_custo(custo_total)}"
    )
    console.print()

    avisos = detectar_discrepancias(df)
    imprimir_discrepancias(avisos)

    imprimir_detalhes(resultados)
    salvar_resultados(titulo, redacao, resultados, df)
    return ResultadoRedacao(numero, titulo, redacao, resultados, df)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--redacao",
        type=int,
        action="append",
        help=(
            "número da redação a avaliar. Pode repetir: "
            "--redacao 1 --redacao 2. Default: 1 e 2"
        ),
    )
    args = parser.parse_args()

    prompt_sistema = carregar_prompt()
    numeros_redacoes = args.redacao or [1, 2]

    console.print("💸 Buscando preços dos modelos no OpenRouter...")
    precos = buscar_precos_modelos()
    precos_encontrados = sum(1 for modelo in MODELS if modelo in precos)
    if precos_encontrados:
        console.print(
            f"[green]✓[/] Preços encontrados para "
            f"{precos_encontrados}/{len(MODELS)} modelo(s).\n"
        )
    else:
        console.print(
            "[yellow]⚠️  Rodando sem preços; tokens ainda serão mostrados.[/yellow]\n"
        )

    resultados_redacoes = [
        executar_redacao(numero, prompt_sistema, precos)
        for numero in numeros_redacoes
    ]

    if len(resultados_redacoes) > 1:
        console.rule("[bold green]Avaliação geral")
        df_geral = construir_dataframe_geral(resultados_redacoes)
        imprimir_tabela_geral(df_geral)
        salvar_resultado_geral(resultados_redacoes, df_geral)


if __name__ == "__main__":
    main()
