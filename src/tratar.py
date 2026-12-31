"""Padroniza o ProUni 2016-2020 e gera uma tabela agregada, sem dados pessoais.

Uso (na pasta do projeto): python src/tratar.py
"""
import collections
import csv
import io
import re
import unicodedata
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BRUTO = RAIZ / "dados" / "bruto"
SAIDA = RAIZ / "dados" / "tratado" / "bolsas.csv"
NOMES = SAIDA.with_name("municipios.csv")

ARQUIVOS = {
    2016: "pda-prouni-2016.csv",
    2017: "pda-prouni-2017.zip",
    2018: "pda-prouni-2018.csv",
    2019: "pda-prouni-2019.zip",
    2020: "ProuniRelatorioDadosAbertos2020.csv",
}
# rótulo de origem (sem acento, maiúsculo) -> rótulo padronizado
MODALIDADE = {"PRESENCIAL": "Presencial", "EAD": "EAD", "EDUCACAO A DISTANCIA": "EAD"}
TIPO = {
    "BOLSA INTEGRAL": "Integral", "INTEGRAL": "Integral",
    "BOLSA PARCIAL 50%": "Parcial", "PARCIAL": "Parcial",
}
# o mesmo município com nomes diferentes em 2016 e de 2017 em diante; os dois nunca aparecem no mesmo ano
RENOMEADOS = {
    ("BA", "GOVERNADOR LOMANTO JUNIOR"): "BARRO PRETO",
    ("MG", "ITABIRINHA DE MANTENA"): "ITABIRINHA",
    ("MG", "TOCOS DO MOGI"): "TOCOS DO MOJI",
    ("MS", "BATAIPORA"): "BATAYPORA",
    ("MT", "CUVERLANDIA"): "CURVELANDIA",
    ("PB", "CAMPO DE SANTANA"): "TACIMA",
    ("PB", "SAO BENTO DE POMBAL"): "SAO BENTINHO",
    ("PB", "SERIDO"): "SAO VICENTE DO SERIDO",
    ("PE", "BELEM DE SAO FRANCISCO"): "BELEM DO SAO FRANCISCO",
    ("PE", "ITAMARACA"): "ILHA DE ITAMARACA",
    ("PE", "LAGOA DO ITAENGA"): "LAGOA DE ITAENGA",
    ("PR", "BELA VISTA DO CAROBA"): "BELA VISTA DA CAROBA",
    ("RJ", "PARATI"): "PARATY",
    ("RJ", "TRAJANO DE MORAIS"): "TRAJANO DE MORAES",
    ("RN", "SAO MIGUEL DE TOUROS"): "SAO MIGUEL DO GOSTOSO",
    ("RS", "CHIAPETA"): "CHIAPETTA",
    ("RS", "SANTANA DO LIVRAMENTO"): "SANT ANA DO LIVRAMENTO",
    ("SC", "PICARRAS"): "BALNEARIO PICARRAS",
    ("SC", "PRESIDENTE CASTELO BRANCO"): "PRESIDENTE CASTELLO BRANCO",
    ("SP", "EMBU"): "EMBU DAS ARTES",
    ("SP", "IPAUCU"): "IPAUSSU",
    ("SP", "MOJI MIRIM"): "MOGI MIRIM",
    ("TO", "COUTO DE MAGALHAES"): "COUTO MAGALHAES",
}


def normalizar(texto):
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return " ".join(sem_acento.upper().split())


def ler(caminho):
    """Devolve as linhas do arquivo como dicionários."""
    if caminho.suffix == ".zip":
        with zipfile.ZipFile(caminho) as z:
            bruto = z.read(z.namelist()[0])
    else:
        bruto = caminho.read_bytes()
    try:
        texto = bruto.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = bruto.decode("latin-1")  # 2016 e 2020
    return csv.DictReader(io.StringIO(texto, newline=""), delimiter=";")


def coluna(linha, *nomes):
    for nome in nomes:
        if nome in linha:
            return linha[nome]
    raise KeyError(nomes)


def nome_exibicao(grafias):
    """Prefere a grafia com acento e apóstrofo e põe em maiúsculas só o início das palavras."""
    grafias = {re.sub('["`´]', "'", g) for g in grafias}
    nome = sorted(grafias, key=lambda g: (g.isascii(), "'" not in g, g))[0].lower()
    nome = re.sub(r"(^|[\s'-])(\w)", lambda m: m[1] + m[2].upper(), nome)
    return re.sub(r"(?<= )(De|Do|Da|Dos|Das|E)(?= )|\bD(?=')", lambda m: m[0].lower(), nome)


def tratar(ano, linhas, grafias):
    """Conta bolsas por (ano, uf, município, modalidade, tipo). Valor desconhecido interrompe."""
    contagem = collections.Counter()
    originais = set()
    vazias = 0
    for linha in linhas:
        if not any(linha.values()):
            vazias += 1
            continue
        uf = normalizar(coluna(linha, "SIGLA_UF_BENEFICIARIO_BOLSA", "UF_BENEFICIARIO"))
        original = coluna(linha, "MUNICIPIO_BENEFICIARIO_BOLSA", "MUNICIPIO_BENEFICIARIO")
        # aspas, hífen e apóstrofo mudam de um ano para outro: viram espaço
        municipio = " ".join(re.sub("[^A-Z]", " ", normalizar(original)).split())
        originais.add((uf, normalizar(original)))
        if (uf, municipio) in RENOMEADOS:
            municipio = RENOMEADOS[uf, municipio]
        else:
            grafias[(uf, municipio)].add(" ".join(original.split()))
        assert linha["ANO_CONCESSAO_BOLSA"] == str(ano), (ano, linha["ANO_CONCESSAO_BOLSA"])
        assert len(uf) == 2 and municipio, (ano, uf, municipio)
        chave = (
            ano, uf, municipio,
            MODALIDADE[normalizar(linha["MODALIDADE_ENSINO_BOLSA"])],
            TIPO[normalizar(linha["TIPO_BOLSA"])],
        )
        contagem[chave] += 1
    # unificar grafias não pode juntar dois municípios diferentes
    assert len(originais) == len({chave[1:3] for chave in contagem}), ano
    return contagem, vazias


def main():
    total = collections.Counter()
    grafias = collections.defaultdict(set)
    for ano, nome in ARQUIVOS.items():
        linhas = list(ler(BRUTO / nome))
        contagem, vazias = tratar(ano, linhas, grafias)
        assert sum(contagem.values()) + vazias == len(linhas), ano
        print(f"{ano}: {len(linhas)} linhas lidas, {vazias} vazias, {sum(contagem.values())} bolsas")
        total += contagem

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with SAIDA.open("w", encoding="utf-8", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["ano", "uf", "municipio", "modalidade", "tipo_bolsa", "bolsas"])
        escritor.writerows([*chave, n] for chave, n in sorted(total.items()))

    with NOMES.open("w", encoding="utf-8", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(["uf", "municipio", "nome"])
        escritor.writerows([uf, municipio, nome_exibicao(g)] for (uf, municipio), g in sorted(grafias.items()))

    with SAIDA.open(encoding="utf-8", newline="") as f:
        assert sum(int(r["bolsas"]) for r in csv.DictReader(f)) == sum(total.values())
    print(f"{SAIDA.relative_to(RAIZ)}: {len(total)} linhas, {sum(total.values())} bolsas")


if __name__ == "__main__":
    main()
