"""
Confere o relatório sem abrir o Power BI.

1. Todo campo usado nos visuais existe no modelo (uma medida renomeada quebraria um visual em silêncio).
2. Os totais da tabela "Conferência dos números" do README são a soma direta da planilha.

Uso: python -m pytest tests/
"""
import json
import re
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
MODELO = RAIZ / "powerbi/RelatorioFinanceiro.SemanticModel/definition/tables"
RELATORIO = RAIZ / "powerbi/RelatorioFinanceiro.Report/definition"


def nome(txt):
    return txt.strip().strip("'")


def test_campos_dos_visuais_existem():
    campos = set()
    for arq in MODELO.glob("*.tmdl"):
        texto = arq.read_text(encoding="utf-8")
        tabela = nome(re.search(r"^table (.+)$", texto, re.M).group(1))
        campos |= {(tabela, nome(c)) for c in re.findall(r"^\t(?:column|measure) ('[^']+'|[^ =\n]+)", texto, re.M)}

    usados = re.findall(r'"Entity": "([^"]+)"\s*}\s*},\s*"Property": "([^"]+)"',
                        "".join(a.read_text(encoding="utf-8") for a in RELATORIO.glob("pages/*/visuals/*/visual.json")))
    assert usados, "nenhum visual encontrado"
    for tabela, campo in usados:
        assert (tabela, campo) in campos, f"{tabela}[{campo}] é usado num visual mas não existe no modelo"


def test_readme_bate_com_a_planilha():
    df = pd.read_excel(RAIZ / "dados/Financial Sample.xlsx").rename(columns={" Sales": "Sales"})
    readme = (RAIZ / "README.md").read_text(encoding="utf-8")
    br = lambda v: f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    assert br(df["Sales"].sum()) in readme
    assert br(df["Profit"].sum()) in readme
    for pais, linha in df.groupby("Country")[["Sales", "Profit"]].sum().iterrows():
        assert br(linha["Sales"]) in readme, f"vendas de {pais} não batem"
        assert br(linha["Profit"]) in readme, f"lucro de {pais} não bate"
    for segmento, lucro in df.groupby("Segment")["Profit"].sum().items():
        assert br(lucro) in readme, f"lucro de {segmento} não bate"
