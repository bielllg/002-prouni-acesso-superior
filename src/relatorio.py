"""Gera relatorio.html (arquivo único, sem internet) a partir de dados/tratado/.

Uso (na pasta do projeto): python src/relatorio.py
"""
import base64
import collections
import csv
import json

from analise import ENTRADA, RAIZ, descobertas

NOMES = RAIZ / "dados" / "tratado" / "municipios.csv"
MODELO = RAIZ / "src" / "modelo.html"
LOGOS = {"__LOGO__": "logo-prouni.png", "__LOGO_ESCURO__": "logo-prouni-escuro.png"}
SAIDA = RAIZ / "relatorio.html"
ORDEM = [("Presencial", "Integral"), ("Presencial", "Parcial"), ("EAD", "Integral"), ("EAD", "Parcial")]
CIDADES_NO_RANKING = 8


def agregar(linhas, nomes):
    """Devolve contagens por lugar e ano, ranking de cidades e número de cidades."""
    totais = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0, 0]))
    cidades = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0])))
    for r in linhas:
        uf, municipio, ano, n = r["uf"], r["municipio"], r["ano"], int(r["bolsas"])
        i = ORDEM.index((r["modalidade"], r["tipo_bolsa"]))
        lugares = ["BR", uf]
        if uf == "MG" and municipio == "BELO HORIZONTE":
            lugares.append("BH")
        for lugar in lugares:
            totais[lugar][ano][i] += n
        for lugar in ("BR", uf):
            soma = cidades[lugar][ano][(uf, municipio)]
            soma[0] += n
            soma[1] += n if r["modalidade"] == "EAD" else 0
    ranking, quantidade = {}, {}
    for lugar, anos in cidades.items():
        ranking[lugar], quantidade[lugar] = {}, {}
        for ano, soma in anos.items():
            quantidade[lugar][ano] = len(soma)
            maiores = sorted(soma.items(), key=lambda item: -item[1][0])[:CIDADES_NO_RANKING]
            ranking[lugar][ano] = [[nomes[chave], chave[0], total, ead] for chave, (total, ead) in maiores]
    return {"totais": totais, "ranking": ranking, "cidades": quantidade}


def main():
    with ENTRADA.open(encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    with NOMES.open(encoding="utf-8", newline="") as f:
        nomes = {(r["uf"], r["municipio"]): r["nome"] for r in csv.DictReader(f)}
    dados = agregar(linhas, nomes)
    dados["descobertas"] = descobertas(linhas)
    ufs = [u for u in dados["totais"] if u not in ("BR", "BH")]
    assert len(ufs) == 27, ufs
    for ano, brasil in dados["totais"]["BR"].items():
        assert sum(brasil) == sum(sum(dados["totais"][u][ano]) for u in ufs), ano
    assert sum(map(sum, dados["totais"]["BR"].values())) == sum(int(r["bolsas"]) for r in linhas)
    pagina = MODELO.read_text(encoding="utf-8")
    for marca, arquivo in LOGOS.items():
        pagina = pagina.replace(marca, "data:image/png;base64," + base64.b64encode((RAIZ / "imagens" / arquivo).read_bytes()).decode())
    pagina = pagina.replace("__DADOS__", json.dumps(dados, ensure_ascii=False, separators=(",", ":")))
    SAIDA.write_text(pagina, encoding="utf-8")
    print(SAIDA.name, SAIDA.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
