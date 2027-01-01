"""Gera o projeto do Power BI (powerbi/ProUni.pbip) a partir das medidas, do tema e dos dados tratados.

Uso (na pasta do projeto): python src/powerbi.py
Atenção: sobrescreve powerbi/ProUni.Report e powerbi/ProUni.SemanticModel.
"""
import csv
import json
import shutil

from analise import ENTRADA, RAIZ, descobertas

PASTA = RAIZ / "powerbi"
MODELO = PASTA / "ProUni.SemanticModel"
RELATORIO = PASTA / "ProUni.Report"
LOGO = RAIZ / "imagens" / "logo-prouni.png"
ESQUEMA = "https://developer.microsoft.com/json-schemas/fabric/"
COLUNAS = {"ano": "int64", "uf": "string", "municipio": "string", "cidade": "string",
           "modalidade": "string", "tipo_bolsa": "string", "quantidade": "int64"}
CORES = {"Presencial": "#3b6ef5", "EAD": "#f26b2c", "Integral": "#7c5cfc", "Parcial": "#0fa678"}
TINTA, FRACA = "#161b33", "#69718c"
ROTULOS = {"ano": "Ano", "uf": "UF", "cidade": "Cidade", "modalidade": "Modalidade", "tipo_bolsa": "Tipo"}
LUGARES = {"Brasil": "#2f55d4", "Minas Gerais": "#ea7a0c", "Belo Horizonte": "#0fa678"}
ROTULOS |= {f"{m} {l}": l for m in ("% EAD", "% Integral", "Variação") for l in LUGARES}  # legenda curta


def gravar(caminho, conteudo):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(conteudo, str):
        conteudo = json.dumps(conteudo, ensure_ascii=False, indent=2) + "\n"
    caminho.write_text(conteudo, encoding="utf-8", newline="\n")


# ---------------- modelo semântico (TMDL) ----------------

def medidas():
    """Lê powerbi/medidas.dax: um bloco por medida, separados por linha em branco."""
    linhas = [l for l in (PASTA / "medidas.dax").read_text(encoding="utf-8").splitlines() if not l.startswith("--")]
    saida = {}
    for bloco in "\n".join(linhas).split("\n\n"):
        if bloco.strip():
            nome, expressao = bloco.strip().split("=", 1)
            saida[nome.strip()] = expressao.strip("\n ")
    return saida


def formato(nome):
    if "pontos" in nome:
        return "+0.0;-0.0;0.0"
    if nome.startswith("Variação"):
        return "+0.0%;-0.0%;0.0%"
    return "0.0%" if nome.startswith("%") else "#,0"


def csv_m(arquivo):
    return (f'Table.PromoteHeaders(Csv.Document(File.Contents(PastaDados & "\\{arquivo}"), '
            '[Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]), [PromoteAllScalars=true])')


def modelo(dax):
    pasta = MODELO / "definition"
    gravar(MODELO / "definition.pbism", {
        "$schema": ESQUEMA + "item/semanticModel/definitionProperties/1.0.0/schema.json", "version": "4.2", "settings": {}})
    gravar(pasta / "database.tmdl", "database\n\tcompatibilityLevel: 1567\n")
    gravar(pasta / "model.tmdl", "model Model\n\tculture: pt-BR\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n"
                                 "\tsourceQueryCulture: pt-BR\n\nref table bolsas\n")
    # o caminho fica num parâmetro para não gravar no repositório a pasta de quem gerou
    gravar(pasta / "expressions.tmdl", 'expression PastaDados = "C:\\ProUni\\dados\\tratado" '
                                       'meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]\n')
    partes = ["table bolsas\n"]
    for nome, expressao in dax.items():
        corpo = "".join(f"\t\t\t{l}\n" for l in expressao.splitlines())
        partes.append(f"\n\tmeasure '{nome}' =\n{corpo}\t\tformatString: {formato(nome)}\n")
    for nome, tipo in COLUNAS.items():
        numero = "\t\tformatString: 0\n" if tipo == "int64" else ""
        partes.append(f"\n\tcolumn {nome}\n\t\tdataType: {tipo}\n{numero}\t\tsummarizeBy: none\n\t\tsourceColumn: {nome}\n")
    tipos = ", ".join(f'{{"{n}", {"Int64.Type" if t == "int64" else "type text"}}}' for n, t in COLUNAS.items())
    consulta = [
        "let",
        f"    Bolsas = {csv_m('bolsas.csv')},",
        f"    Nomes = {csv_m('municipios.csv')},",
        '    Junta = Table.NestedJoin(Bolsas, {"uf", "municipio"}, Nomes, {"uf", "municipio"}, "n", JoinKind.LeftOuter),',
        '    Abre = Table.ExpandTableColumn(Junta, "n", {"nome"}, {"cidade"}),',
        # a coluna não pode se chamar "bolsas": o Power BI ignora maiúsculas e há a medida Bolsas
        '    Renomeia = Table.RenameColumns(Abre, {{"bolsas", "quantidade"}}),',
        f"    Tipos = Table.TransformColumnTypes(Renomeia, {{{tipos}}})",
        "in",
        "    Tipos",
    ]
    partes.append("\n\tpartition bolsas = m\n\t\tmode: import\n\t\tsource =\n" + "".join(f"\t\t\t\t{l}\n" for l in consulta))
    gravar(pasta / "tables" / "bolsas.tmdl", "".join(partes))


# ---------------- relatório (PBIR) ----------------

def lit(valor):
    if isinstance(valor, bool):
        texto = "true" if valor else "false"
    elif isinstance(valor, int):
        texto = f"{valor}L"
    elif isinstance(valor, float):
        texto = f"{valor:g}D"
    else:
        texto = "'" + valor.replace("'", "''") + "'"
    return {"expr": {"Literal": {"Value": texto}}}


def cor(hexa):
    return {"solid": {"color": lit(hexa)}}


def campo(nome):
    tipo = "Column" if nome in COLUNAS else "Measure"
    return {tipo: {"Expression": {"SourceRef": {"Entity": "bolsas"}}, "Property": nome}}


def projecao(nome):
    assert nome in COLUNAS or nome in MEDIDAS, nome
    saida = {"field": campo(nome), "queryRef": f"bolsas.{nome}", "nativeQueryRef": nome}
    if nome in ROTULOS:
        saida["displayName"] = ROTULOS[nome]
    return saida


def visual(nome, tipo, caixa, papeis=None, titulo=None, alt=None, objetos=None, ordem=None, extra=None):
    x, y, w, h = caixa
    v = {"visualType": tipo, "drillFilterOtherVisuals": True}
    if papeis:
        v["query"] = {"queryState": {p: {"projections": [projecao(c) for c in cs]} for p, cs in papeis.items()}}
        if ordem:
            pares = [(ordem, "Descending")] if isinstance(ordem, str) else ordem
            v["query"]["sortDefinition"] = {"sort": [{"field": campo(c), "direction": d} for c, d in pares], "isDefaultSort": False}
    if objetos:
        v["objects"] = objetos
    moldura = {}
    if titulo:
        moldura["title"] = [{"properties": {"show": lit(True), "text": lit(titulo)}}]
    if alt:
        moldura["general"] = [{"properties": {"altText": lit(alt)}}]
    if moldura:
        v["visualContainerObjects"] = moldura
    v.update(extra or {})
    return {"$schema": ESQUEMA + "item/report/definition/visualContainer/1.0.0/schema.json", "name": nome,
            "position": {"x": x, "y": y, "z": 0, "width": w, "height": h}, "visual": v}


def texto(nome, caixa, *paragrafos):
    """paragrafos: (texto, tamanho em pt, cor, negrito)"""
    blocos = [{"textRuns": [{"value": t, "textStyle": {"fontSize": f"{s}pt", "color": c,
                                                       **({"fontWeight": "bold"} if n else {})}}]}
              for t, s, c, n in paragrafos]
    return visual(nome, "textbox", caixa, objetos={"general": [{"properties": {"paragraphs": blocos}}]})


def logo(y):
    imagem = {"expr": {"ResourcePackageItem": {"PackageName": "RegisteredResources", "PackageType": 1, "ItemName": LOGO.name}}}
    return visual("logo", "image", (20, y, 236, 78), alt="Prouni, Programa Universidade para Todos",
                  objetos={"general": [{"properties": {"imageUrl": imagem}}], "imageScaling": props(imageScalingType="Fit")})


def cores_por_categoria(coluna, *valores):
    return {"dataPoint": [{
        "properties": {"fill": cor(CORES[v])},
        "selector": {"data": [{"scopeId": {"Comparison": {"ComparisonKind": 0, "Left": campo(coluna),
                                                          "Right": {"Literal": {"Value": f"'{v}'"}}}}}]},
    } for v in valores]}


def props(**valores):
    return [{"properties": {k: lit(v) for k, v in valores.items()}}]


def eixos(**valor):
    """Sem título nos eixos: o título do visual já diz o que é."""
    return {"categoryAxis": props(showAxisTitle=False), "valueAxis": props(showAxisTitle=False, **valor)}


def tabela(fonte, folga):
    """Linhas finas no lugar das listras, cabeçalho discreto e total em destaque."""
    def bloco(numeros=None, **cores):
        return [{"properties": {**{k: cor(c) for k, c in cores.items()}, **{k: lit(v) for k, v in (numeros or {}).items()}}}]
    return {
        "grid": bloco({"gridVertical": False, "gridHorizontal": True, "gridHorizontalWeight": 1.0, "rowPadding": folga},
                      gridHorizontalColor="#e8ebf5", outlineColor="#e8ebf5"),
        "columnHeaders": bloco({"fontSize": fonte, "bold": True}, fontColor=FRACA, backColor="#f4f6fc"),
        "rowHeaders": bloco({"fontSize": fonte}, fontColor=TINTA),
        "values": bloco({"fontSize": fonte}, fontColorPrimary=TINTA, fontColorSecondary=TINTA,
                        backColorPrimary="#ffffff", backColorSecondary="#ffffff"),
        "total": bloco({"fontSize": fonte, "bold": True}, fontColor=TINTA, backColor="#f4f6fc"),
    }


def tabela_cidades():
    objetos = tabela(10.0, 2.0)
    objetos["columnHeaders"][0]["properties"]["autoSizeColumnWidth"] = lit(False)
    objetos["columnWidth"] = [{"properties": {"value": lit(w)}, "selector": {"metadata": f"bolsas.{c}"}}
                              for c, w in (("cidade", 150.0), ("uf", 38.0), ("Bolsas", 110.0), ("% EAD", 62.0))]
    objetos["columnFormatting"] = [{"properties": {"dataBars": {
        "positiveColor": cor("#c9d7fd"), "negativeColor": cor("#c9d7fd"), "axisColor": cor("#ffffff"),
        "reverseDirection": lit(False), "hideText": lit(False)}}, "selector": {"metadata": "bolsas.Bolsas"}}]
    return objetos


def so_anos(*anos):
    return {"Version": 2, "From": [{"Name": "b", "Entity": "bolsas", "Type": 0}],
            "Where": [{"Condition": {"In": {
                "Expressions": [{"Column": {"Expression": {"SourceRef": {"Source": "b"}}, "Property": "ano"}}],
                "Values": [[{"Literal": {"Value": f"{a}L"}}] for a in anos]}}}]}


def filtro_ano(nome, caixa):
    objetos = {
        "data": [{"properties": {"mode": lit("Dropdown")}}],
        "selection": [{"properties": {"singleSelect": lit(True)}}],
        "general": [{"properties": {"filter": {"filter": so_anos(2020)}}}],
    }
    return visual(nome, "slicer", caixa, {"Values": ["ano"]}, objetos=objetos, alt="Escolha do ano",
                  extra={"syncGroup": {"groupName": "ano", "fieldChanges": True, "filterChanges": True}})


def linhas(nome, caixa, medida, titulo, **eixo):
    """Uma medida nos três lugares da pergunta, ano a ano."""
    return visual(nome, "lineChart", caixa, {"Category": ["ano"], "Y": [f"{medida} {l}" for l in LUGARES]},
                  titulo=titulo, alt=f"Linhas: {titulo[0].lower() + titulo[1:]} (Brasil, Minas Gerais e Belo Horizonte), de 2016 a 2020",
                  objetos={**eixos(**eixo), "dataPoint": [
                      {"properties": {"fill": cor(c)}, "selector": {"metadata": f"bolsas.{medida} {l}"}} for l, c in LUGARES.items()]})


def meio_quadro(v, **margem):
    """Texto e gráfico encostados e sem borda formam um quadro só; sobrepostos, um clique no texto esconderia o gráfico."""
    v["visual"]["visualContainerObjects"] = {**v["visual"].get("visualContainerObjects", {}), "title": props(show=False),
                                             "border": props(show=False), "padding": props(**margem)}
    return v


def graficos_achados(caixas):
    """Um gráfico para cada descoberta, na mesma ordem de descobertas()."""
    numeros = {"categoryAxis": props(showAxisTitle=False, fontSize=8.0, axisType="Categorical"), "legend": props(show=False),
               "valueAxis": props(show=False, showAxisTitle=False, start=0.0, gridlineShow=False),
               "labels": props(show=True, fontSize=9.0, labelDisplayUnits=1.0)}

    def duas_pontas(nome, caixa, coluna, sentido, *valores):
        # a coluna entra também como série só para cada valor manter a cor que tem nas outras páginas
        v = visual(nome, "barChart", caixa, {"Category": [coluna, "ano"], "Y": ["Bolsas"], "Series": [coluna]},
                   ordem=[(coluna, sentido), ("ano", "Ascending")], objetos={**cores_por_categoria(coluna, *valores), **numeros,
                            "categoryAxis": props(showAxisTitle=False, fontSize=9.0, concatenateLabels=True, maxMarginFactor=50)},
                   alt=f"Barras: bolsas {valores[0]} e {valores[1]} em 2016 e em 2020")
        for p in v["visual"]["query"]["queryState"]["Category"]["projections"]:
            p["active"] = True  # mostra os dois níveis, "Presencial 2016"
        v["filterConfig"] = {"filters": [{"name": f"anos-{nome}", "field": campo("ano"), "type": "Categorical", "filter": so_anos(2016, 2020)}]}
        return v

    lugares = linhas("grafico-4", caixas[3], "Variação", "Variação das bolsas desde 2016")
    lugares["visual"]["objects"] |= {"legend": props(show=True, position="Top", showTitle=False, fontSize=9.0),
                                    "categoryAxis": props(showAxisTitle=False, fontSize=8.0, axisType="Categorical")}
    return [meio_quadro(v, top=34.0, bottom=14.0, left=4.0, right=14.0) for v in (
        visual("grafico-1", "columnChart", caixas[0], {"Category": ["ano"], "Y": ["Bolsas"]}, ordem=[("ano", "Ascending")],
               objetos={"dataPoint": [{"properties": {"fill": cor(CORES["Presencial"])}}], **numeros},
               alt="Colunas: total de bolsas de 2016 a 2020"),
        duas_pontas("grafico-2", caixas[1], "modalidade", "Descending", "Presencial", "EAD"),
        duas_pontas("grafico-3", caixas[2], "tipo_bolsa", "Ascending", "Integral", "Parcial"),
        lugares)]


def paginas(achados):
    estados_cabem = {"categoryAxis": props(showAxisTitle=False, fontSize=8.0), "valueAxis": props(show=False, showAxisTitle=False),
                     "labels": props(show=True, fontSize=8.0, labelDisplayUnits=1.0)}  # sem o eixo de baixo, os 27 cabem
    rodape = ("Fonte: MEC, ProUni, bolsas concedidas 2016–2020 (ODbL). MG e BH: residência do beneficiário. "
              "2016 confere com o Sisprouni (via ABMES); 2017–2018 até 1,8% abaixo; 2019–2020 sem fonte independente.", 9, FRACA, False)

    descoberta = [logo(14), texto("titulo", (268, 14, 988, 78), ("O que mudou no ProUni entre 2016 e 2020", 20, TINTA, True),
                        ("Brasil. Quatro pontos principais.", 11, FRACA, False))]
    tons = ["#3b6ef5", CORES["Presencial"], CORES["Parcial"], LUGARES["Belo Horizonte"]]
    cantos = [(24 + 622 * (i % 2), 104 + 290 * (i // 2)) for i in range(4)]
    mini = graficos_achados([(x + 316, y, 294, 278) for x, y in cantos])
    for i, (d, tom) in enumerate(zip(achados, tons)):
        caixa = (*cantos[i], 316, 278)
        descoberta.append(meio_quadro(texto(f"achado-{i + 1}", caixa, (d["titulo"], 14, TINTA, True), (d["numero"], 34, tom, True),
                                            (d["medida"], 10, FRACA, False), (d["texto"], 12, TINTA, False)), top=10.0, left=12.0))
        descoberta.append(mini[i])
    descoberta.append(texto("rodape", (24, 676, 1232, 42), rodape))

    barras_ano = {"Category": ["ano"], "Y": ["Bolsas"]}
    geral = [
        logo(4),
        texto("titulo", (268, 4, 420, 78), ("Visão geral", 20, TINTA, True), ("Sem lugar marcado, vale o Brasil.", 10, FRACA, False)),
        visual("filtro-lugar", "slicer", (700, 4, 300, 78), {"Values": ["uf", "cidade"]},
               objetos={"data": [{"properties": {"mode": lit("Dropdown")}}], "general": props(selfFilterEnabled=True)},
               alt="Escolha do estado e da cidade"),
        filtro_ano("filtro-ano", (1012, 4, 248, 78)),
        *[visual(f"cartao-{i + 1}", "card", (20 + 313 * i, 84, 301, 100), {"Values": [m]}, titulo=t, alt=t,
                 objetos={"categoryLabels": props(show=False), "labels": props(labelDisplayUnits=1.0)})
          for i, (m, t) in enumerate((("Bolsas", "Bolsas concedidas"), ("Variação desde 2016", "Variação desde 2016"),
                                       ("% EAD", "Parte em EAD"), ("% Integral", "Parte integral")))],
        visual("colunas-modalidade", "columnChart", (20, 196, 410, 252), {**barras_ano, "Series": ["modalidade"]},
               titulo="Bolsas por ano e modalidade", alt="Colunas empilhadas: bolsas presenciais e EAD de 2016 a 2020",
               objetos={**cores_por_categoria("modalidade", "Presencial", "EAD"), **eixos(labelDisplayUnits=1000.0),
                        "legend": props(showTitle=False)}),
        visual("colunas-tipo", "columnChart", (442, 196, 410, 252), {**barras_ano, "Series": ["tipo_bolsa"]},
               titulo="Bolsas por ano e tipo", alt="Colunas empilhadas: bolsas integrais e parciais de 2016 a 2020",
               objetos={**cores_por_categoria("tipo_bolsa", "Integral", "Parcial"), **eixos(labelDisplayUnits=1000.0),
                        "legend": props(showTitle=False)}),
        visual("matriz", "pivotTable", (864, 196, 396, 252),
               {"Rows": ["modalidade"], "Columns": ["tipo_bolsa"], "Values": ["Bolsas"]},
               titulo="Modalidade por tipo no ano", objetos=tabela(12.0, 8.0), alt="Matriz de bolsas por modalidade e tipo no ano escolhido"),
        linhas("linhas-ead", (20, 460, 614, 220), "% EAD", "Parte em EAD por lugar", start=0.0, end=0.4),
        linhas("linhas-integral", (646, 460, 614, 220), "% Integral", "Parte integral por lugar", start=0.0, end=1.0),
        texto("rodape", (20, 682, 1240, 38), rodape),
    ]

    estados = [
        logo(4),
        texto("titulo", (268, 4, 420, 78), ("Estados e cidades", 20, TINTA, True), ("Clique em um estado para ver só as cidades dele.", 10, FRACA, False)),
        filtro_ano("filtro-ano-estados", (1012, 4, 248, 78)),
        visual("uf-bolsas", "barChart", (20, 84, 410, 596), {"Category": ["uf"], "Y": ["Bolsas"]}, ordem="Bolsas", objetos=estados_cabem,
               titulo="Bolsas por estado", alt="Barras com o total de bolsas de cada estado, do maior para o menor"),
        visual("uf-ead", "barChart", (442, 84, 410, 596), {"Category": ["uf"], "Y": ["% EAD"]}, ordem="% EAD", objetos=estados_cabem,
               titulo="Parte em EAD por estado", alt="Barras com a parte em EAD de cada estado, da maior para a menor"),
        visual("cidades", "tableEx", (864, 84, 396, 596), {"Values": ["cidade", "uf", "Bolsas", "% EAD"]}, ordem="Bolsas", objetos=tabela_cidades(),
               titulo="Cidades", alt="Tabela de cidades com total de bolsas e parte em EAD"),
        texto("rodape", (20, 682, 1240, 38), rodape),
    ]

    for v in estados:
        if v["name"].startswith("uf-"):  # sem margem interna, sobra altura para mais estados
            v["visual"]["visualContainerObjects"]["padding"] = props(top=0.0, bottom=0.0)

    graficos = ["colunas-modalidade", "colunas-tipo", "linhas-ead", "linhas-integral"]
    # pares (origem, destino) em que o clique não filtra: os gráficos mostram todos os anos e as tabelas são só leitura
    fixos = [("filtro-ano", g) for g in graficos]
    fixos += [("matriz", v) for v in graficos + [f"cartao-{i}" for i in range(1, 5)]]
    # cada descoberta é fixa: clicar num gráfico não muda os outros
    nomes = [v["name"] for v in mini]
    isolados = [(o, d) for o in nomes for d in nomes if o != d]
    return [("descobertas", "Descobertas", descoberta, isolados), ("visao-geral", "Visão geral", geral, fixos),
            ("estados", "Estados e cidades", estados, [("cidades", "uf-bolsas"), ("cidades", "uf-ead")])]


def relatorio(achados):
    pasta = RELATORIO / "definition"
    base = ESQUEMA + "item/report/definition/"
    gravar(RELATORIO / "definition.pbir", {"$schema": ESQUEMA + "item/report/definitionProperties/1.0.0/schema.json",
                                           "version": "4.0", "datasetReference": {"byPath": {"path": "../ProUni.SemanticModel"}}})
    gravar(pasta / "version.json", {"$schema": base + "versionMetadata/1.0.0/schema.json", "version": "2.0.0"})
    gravar(pasta / "report.json", {
        "$schema": base + "report/1.0.0/schema.json",
        "themeCollection": {
            "baseTheme": {"name": "CY24SU10", "reportVersionAtImport": "5.55", "type": "SharedResources"},
            "customTheme": {"name": "ProUni.json", "reportVersionAtImport": "5.55", "type": "RegisteredResources"},
        },
        "layoutOptimization": "None",
        "resourcePackages": [{"name": "RegisteredResources", "type": "RegisteredResources",
                              "items": [{"name": "ProUni.json", "path": "ProUni.json", "type": "CustomTheme"},
                                        {"name": LOGO.name, "path": LOGO.name, "type": "Image"}]}],
    })
    tema = RELATORIO / "StaticResources" / "RegisteredResources" / "ProUni.json"
    tema.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PASTA / "tema.json", tema)
    shutil.copyfile(LOGO, tema.with_name(LOGO.name))

    todas = paginas(achados)
    gravar(pasta / "pages" / "pages.json", {"$schema": base + "pagesMetadata/1.0.0/schema.json",
                                            "pageOrder": [p[0] for p in todas], "activePageName": todas[0][0]})
    for nome, titulo, visuais, fixos in todas:
        pagina = {"$schema": base + "page/1.0.0/schema.json", "name": nome, "displayName": titulo,
                  "displayOption": "FitToPage", "height": 720, "width": 1280}
        if fixos:
            pagina["visualInteractions"] = [{"source": o, "target": d, "type": "NoFilter"} for o, d in fixos]
        assert {n for par in fixos for n in par} <= {v["name"] for v in visuais}, fixos
        assert len({v["name"] for v in visuais}) == len(visuais), nome
        gravar(pasta / "pages" / nome / "page.json", pagina)
        for ordem, v in enumerate(visuais):
            p = v["position"]
            assert p["x"] + p["width"] <= 1280 and p["y"] + p["height"] <= 720, (nome, v["name"])
            p["tabOrder"] = len(visuais) - 1 - ordem  # o Power BI vai do maior para o menor
            gravar(pasta / "pages" / nome / "visuals" / v["name"] / "visual.json", v)


def main():
    global MEDIDAS
    MEDIDAS = medidas()
    assert not {m.lower() for m in MEDIDAS} & set(COLUNAS), "medida com nome de coluna"
    with ENTRADA.open(encoding="utf-8", newline="") as f:
        achados = descobertas(list(csv.DictReader(f)))
    for pasta in (MODELO / "definition", RELATORIO / "definition"):
        shutil.rmtree(pasta, ignore_errors=True)
    modelo(MEDIDAS)
    relatorio(achados)
    gravar(PASTA / "ProUni.pbip", {"$schema": ESQUEMA + "pbip/pbipProperties/1.0.0/schema.json", "version": "1.0",
                                   "artifacts": [{"report": {"path": "ProUni.Report"}}],
                                   "settings": {"enableAutoRecovery": True}})
    print(len(MEDIDAS), "medidas;", sum(1 for _ in RELATORIO.rglob("visual.json")), "visuais")


if __name__ == "__main__":
    main()
