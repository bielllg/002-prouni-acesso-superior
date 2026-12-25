"""Gera relatorio.html (arquivo único, sem internet) a partir de dados/tratado/bolsas.csv.

Uso (na pasta do projeto): python src/relatorio.py
"""
import collections
import csv
import json

from analise import ENTRADA, LUGARES, RAIZ

SAIDA = RAIZ / "relatorio.html"
MODELO = RAIZ / "src" / "modelo.html"


def main():
    with ENTRADA.open(encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    dados = {}
    for lugar, filtro in LUGARES.items():
        anos = collections.defaultdict(collections.Counter)
        for r in filter(filtro, linhas):
            anos[r["ano"]][f'{r["modalidade"]}|{r["tipo_bolsa"]}'] += int(r["bolsas"])
        dados[lugar] = anos
    assert sum(sum(c.values()) for c in dados["Brasil"].values()) == sum(int(r["bolsas"]) for r in linhas)
    SAIDA.write_text(MODELO.read_text(encoding="utf-8").replace("__DADOS__", json.dumps(dados, ensure_ascii=False)), encoding="utf-8")
    print(SAIDA.name, SAIDA.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
