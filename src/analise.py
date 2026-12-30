"""Calcula os indicadores e desenha os gráficos a partir de dados/tratado/bolsas.csv.

Uso (na pasta do projeto): python src/analise.py
"""
import collections
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

RAIZ = Path(__file__).resolve().parent.parent
ENTRADA = RAIZ / "dados" / "tratado" / "bolsas.csv"
INDICADORES = RAIZ / "dados" / "tratado" / "indicadores.csv"
IMAGENS = RAIZ / "imagens"

LUGARES = {
    "Brasil": lambda r: True,
    "Minas Gerais": lambda r: r["uf"] == "MG",
    "Belo Horizonte": lambda r: r["uf"] == "MG" and r["municipio"] == "BELO HORIZONTE",
}
CORES = {"Brasil": "#2a78d6", "Minas Gerais": "#1baf7a", "Belo Horizonte": "#eda100"}
FONTE = "Fonte: MEC, ProUni, bolsas concedidas 2016–2020. Local = residência do beneficiário."
TINTA, TINTA_FRACA, GRADE, FUNDO = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"


def indicadores(linhas):
    saida = []
    for lugar, filtro in LUGARES.items():
        soma = collections.defaultdict(collections.Counter)
        for r in filter(filtro, linhas):
            n = int(r["bolsas"])
            soma[int(r["ano"])].update(total=n, **{r["modalidade"]: n, r["tipo_bolsa"]: n})
        anterior = None
        for ano in sorted(soma):
            c = soma[ano]
            assert c["EAD"] + c["Presencial"] == c["total"] == c["Integral"] + c["Parcial"], (lugar, ano)
            saida.append({
                "lugar": lugar, "ano": ano, "bolsas": c["total"],
                "variacao_pct": "" if anterior is None else round(100 * (c["total"] / anterior - 1), 1),
                "ead_pct": round(100 * c["EAD"] / c["total"], 1),
                "integral_pct": round(100 * c["Integral"] / c["total"], 1),
            })
            anterior = c["total"]
    return saida


def br(valor, casas=1):
    return f"{valor:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def descobertas(linhas):
    """As quatro descobertas principais (Brasil, 2016 contra 2020), usadas no HTML e no Power BI."""
    c = collections.Counter()
    for r in linhas:
        lugares = ["BR", r["uf"]] + (["BH"] if LUGARES["Belo Horizonte"](r) else [])
        for lugar in lugares:
            for chave in ("total", r["modalidade"], r["tipo_bolsa"]):
                c[lugar, int(r["ano"]), chave] += int(r["bolsas"])

    def muda(chave="total", lugar="BR", de=2016, ate=2020):
        return 100 * (c[lugar, ate, chave] / c[lugar, de, chave] - 1)

    def fatia(ano, chave, lugar="BR"):
        return 100 * c[lugar, ano, chave] / c[lugar, ano, "total"]

    def pct(v):
        return ("+" if v > 0 else "−") + br(abs(v)) + "%"

    def barras(*itens):
        return [[rotulo, valor, br(valor, 0), cor] for rotulo, valor, cor in itens]

    ufs = {r["uf"] for r in linhas}
    ead_subiu = sum(fatia(2020, "EAD", u) > fatia(2016, "EAD", u) for u in ufs)
    # as frases abaixo afirmam o sentido das mudanças: se os dados mudarem, falhar aqui
    assert muda() < 0 and muda("Presencial") < 0 < muda("EAD")
    assert muda("Parcial") < muda("Integral") < 0
    assert muda(lugar="BH") < muda(lugar="BR") < muda(lugar="MG") < 0
    assert muda(de=2019) < muda(ate=2019)

    return [
        {
            "titulo": "O ProUni concedeu menos bolsas", "numero": pct(muda()), "medida": "no total de bolsas",
            "texto": f"De {br(c['BR', 2016, 'total'], 0)} em 2016 para {br(c['BR', 2020, 'total'], 0)} em 2020. "
                     f"A maior parte da queda veio em 2020, com {pct(muda(de=2019))} sobre 2019.",
            "barras": barras(*[(str(a), c["BR", a, "total"], "azul") for a in range(2016, 2021)]),
            "ir": {"tela": "geral", "lugar": "BR", "ano": 2020, "dim": "mod"},
        },
        {
            "titulo": "A queda foi no ensino presencial", "numero": pct(muda("Presencial")), "medida": "em bolsas presenciais",
            "texto": f"Enquanto isso, o EAD cresceu {br(muda('EAD'))}%. A fatia do EAD passou de {br(fatia(2016, 'EAD'))}% "
                     f"para {br(fatia(2020, 'EAD'))}% e subiu em {ead_subiu} dos {len(ufs)} estados.",
            "barras": barras(*[(f"{m} {a}", c["BR", a, m], m.lower()) for m in ("Presencial", "EAD") for a in (2016, 2020)]),
            "ir": {"tela": "estados", "lugar": "BR", "ano": 2020, "metrica": "ead"},
        },
        {
            "titulo": "A fatia integral subiu, o número não", "numero": pct(muda("Parcial")), "medida": "em bolsas parciais",
            "texto": f"As integrais passaram de {br(fatia(2016, 'Integral'))}% para {br(fatia(2020, 'Integral'))}% das bolsas "
                     f"porque as parciais caíram muito mais. As integrais também caíram, {br(-muda('Integral'))}%.",
            "barras": barras(*[(f"{t} {a}", c["BR", a, t], t.lower()) for t in ("Integral", "Parcial") for a in (2016, 2020)]),
            "ir": {"tela": "geral", "lugar": "BR", "ano": 2020, "dim": "tipo"},
        },
        {
            "titulo": "Belo Horizonte perdeu mais", "numero": pct(muda(lugar="BH")), "medida": "em bolsas em BH",
            "texto": f"A queda em BH foi maior que em Minas Gerais ({pct(muda(lugar='MG'))}) e no Brasil ({pct(muda())}). "
                     f"Em 2020, o EAD era {br(fatia(2020, 'EAD', 'BH'))}% das bolsas na cidade, contra {br(fatia(2020, 'EAD'))}% no país.",
            "barras": [[nome, -muda(lugar=l), pct(muda(lugar=l)), l.lower()]
                       for nome, l in (("Belo Horizonte", "BH"), ("Brasil", "BR"), ("Minas Gerais", "MG"))],
            "ir": {"tela": "geral", "lugar": "BH", "ano": 2020, "dim": "mod"},
        },
    ]


def estilo(ax, anos):
    ax.set_facecolor(FUNDO)
    ax.set_xticks(anos)
    ax.grid(axis="y", color=GRADE, linewidth=0.8)
    ax.tick_params(colors=TINTA_FRACA, length=0)
    for lado in ("top", "right", "left"):
        ax.spines[lado].set_visible(False)
    ax.spines["bottom"].set_color(GRADE)


def participacao(dados, campo, titulo, arquivo):
    fig, ax = plt.subplots(figsize=(9, 5), facecolor=FUNDO)
    anos = sorted({d["ano"] for d in dados})
    for lugar, cor in CORES.items():
        y = [d[campo] for d in dados if d["lugar"] == lugar]
        ax.plot(anos, y, color=cor, linewidth=2, marker="o", markersize=8,
                markeredgecolor=FUNDO, markeredgewidth=1.5, label=lugar)
    # rótulos só no primeiro e no último ano, afastados quando os valores se aproximam
    for ano, dx, lado in ((anos[0], -10, "right"), (anos[-1], 10, "left")):
        anterior = None
        for valor in sorted(d[campo] for d in dados if d["ano"] == ano):
            pos = valor if anterior is None else max(valor, anterior + 2.6)
            ax.annotate(br(valor) + "%", (ano, pos), xytext=(dx, 0), textcoords="offset points",
                        ha=lado, va="center", color=TINTA, fontsize=9)
            anterior = pos
    estilo(ax, anos)
    ax.set_xlim(anos[0] - 0.5, anos[-1] + 0.5)
    ax.set_ylim(0, max(d[campo] for d in dados) * 1.15)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}%"))
    ax.set_title(titulo, loc="left", color=TINTA, fontsize=13, pad=34)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1), ncol=3, frameon=False, labelcolor=TINTA)
    fig.text(0.01, 0.01, FONTE, color=TINTA_FRACA, fontsize=8)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(IMAGENS / arquivo, dpi=150)
    plt.close(fig)


def totais(dados):
    fig, eixos = plt.subplots(1, 3, figsize=(11, 4), facecolor=FUNDO)
    for ax, lugar in zip(eixos, LUGARES):
        serie = [d for d in dados if d["lugar"] == lugar]
        anos = [d["ano"] for d in serie]
        barras = ax.bar(anos, [d["bolsas"] for d in serie], width=0.65, color=CORES["Brasil"])
        ax.bar_label(barras, labels=[br(d["bolsas"] / 1000) for d in serie], color=TINTA, fontsize=9, padding=2)
        estilo(ax, anos)
        ax.set_yticks([])
        ax.grid(False)
        ax.margins(y=0.12)
        ax.set_title(lugar, loc="left", color=TINTA, fontsize=11)
    fig.suptitle("Bolsas concedidas por ano (em milhares; cada painel tem sua própria escala)",
                 x=0.01, ha="left", color=TINTA, fontsize=13)
    fig.text(0.01, 0.01, FONTE, color=TINTA_FRACA, fontsize=8)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(IMAGENS / "bolsas-por-ano.png", dpi=150)
    plt.close(fig)


def main():
    with ENTRADA.open(encoding="utf-8", newline="") as f:
        dados = indicadores(list(csv.DictReader(f)))
    assert len(dados) == len(LUGARES) * 5
    with INDICADORES.open("w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=dados[0])
        escritor.writeheader()
        escritor.writerows(dados)
    IMAGENS.mkdir(exist_ok=True)
    participacao(dados, "ead_pct", "Participação do EAD nas bolsas concedidas", "participacao-ead.png")
    participacao(dados, "integral_pct", "Participação das bolsas integrais", "participacao-integral.png")
    totais(dados)
    for d in dados:
        print(*d.values(), sep="\t")


if __name__ == "__main__":
    main()
