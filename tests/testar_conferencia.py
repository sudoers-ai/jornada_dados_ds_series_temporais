# -*- coding: utf-8 -*-
"""
Testa a conferencia com entregas montadas na mao: o que ela tem de aceitar e o
que tem de recusar. Grava numa pasta temporaria, sem tocar nas suas entregas.

    python tests/testar_conferencia.py        (dentro do container)
"""
import contextlib
import importlib
import io
import os
import shutil
import sys
import tempfile

import nbformat
import numpy as np
import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.etapas import ETAPAS, notebook     # noqa: E402

cf = importlib.import_module("liga.conferir")        # "from liga import conferir" traz a funcao
entrega = importlib.import_module("liga.entrega")
REF = cf.referencia()
NOVOS = {"dias_de_treino", "lags"}          # gravados so a partir desta versao


@contextlib.contextmanager
def pasta():
    tmp, antes = tempfile.mkdtemp(), entrega.PASTA
    entrega.PASTA = tmp
    try:
        yield
    finally:
        entrega.PASTA = antes
        shutil.rmtree(tmp, ignore_errors=True)


def mudo(fn, *a, **k):
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        fn(*a, **k)
    return saida.getvalue()


def concluida(n):
    """A entrega certa como a versao anterior do curso gravava (sem os campos novos)."""
    return {k: v for k, v in REF[str(n)].items() if k not in NOVOS}


def passa(n, **troca):
    with pasta():
        mudo(entrega.entregar, n, dict(concluida(n), **troca))
        return cf.conferiu(n)


def celulas(n, *trechos):
    nb = nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4)
    codigo = [c.source for c in nb.cells if c.cell_type == "code"]
    return "\n".join(next(c for c in codigo if t in c) for t in trechos)


def rodar(codigo, **ns):
    """Roda celulas do notebook e devolve o que elas entregaram (ou None)."""
    entregue = []
    ns.update(entregar=lambda n, d: entregue.append(d), conferir=lambda n: None, pd=pd)
    mudo(exec, codigo, ns)
    return entregue[0] if entregue else None


def test_quem_concluiu_pela_versao_anterior_continua_concluido():
    for n, _, _ in ETAPAS:
        assert passa(n), n


def test_so_o_sarima_tem_3_kg_de_folga():
    ref = REF["3"]["mae_sarima"]
    assert passa(3, mae_sarima=ref + 1.87) and passa(3, mae_sarima=ref - 2.9)
    assert not passa(3, mae_sarima=ref + 3.5)
    assert not passa(4, mae_boosting=REF["4"]["mae_boosting"] + 1.87)


def test_etapa_2_pede_os_dias_de_treino():
    dias = REF["2"].get("dias_de_treino", [1771, 1820])
    assert passa(2, dias_de_treino=dias)
    assert not passa(2, dias_de_treino=[dias[0] - 1, dias[1]])
    assert not passa(2, dias_de_treino=None)


def test_etapa_2_datas_viram_texto_e_sem_os_dias_nao_entrega():
    codigo = "resumo = []\n" + celulas(2, "usa_futuro = None", "entregar(2")
    datas = [{k: pd.Timestamp(v) for k, v in c.items()} for c in REF["2"]["cortes"]]
    assert rodar(codigo, cortes=datas, dias_de_treino=None) is None
    feito = rodar(codigo, cortes=datas, dias_de_treino=[np.int64(1), np.int64(2)])
    assert feito["cortes"] == REF["2"]["cortes"] and feito["horizonte"] == 7


def test_etapa_4_entrega_e_confere_as_defasagens():
    codigo = "import numbers\n" + celulas(4, "regua(s, cortes)", "entregar(4")
    base = dict(s=None, cortes=None, regua=lambda s, c: {"mae_sazonal": 100.0})
    assert rodar(codigo, resultado={"mae": 1.0}, lags=None, **base) is None
    feito = rodar(codigo, resultado=np.float64(1.5), lags=(21, 7, 14), **base)
    assert feito == {"mae_boosting": 1.5, "lags": [7, 14, 21]}
    assert passa(4, lags=[7, 14, 21]) and not passa(4, lags=[1, 2, 3]) and not passa(4, lags=None)


def test_a_ordem_das_defasagens_nao_muda_o_resultado():
    from liga.modelos import atributos
    serie = pd.Series(range(60), index=pd.date_range("2024-01-01", periods=60), dtype=float)
    assert list(atributos(serie, lags=(21, 7, 14)).columns) == list(atributos(serie, lags=(7, 14, 21)).columns)


def test_etapa_5_aceita_o_numero():
    codigo = "import numbers\n" + celulas(5, "regua(s, cortes)", "entregar(5")
    base = dict(s=None, cortes=None, modelo_boosting=None, regua=lambda s, c: {"mae_sazonal": 100.0},
                backtest_ml=lambda *a, **k: {"mae": 2.0})
    for resultado in (1.5, {"mae": 1.5}):
        assert rodar(codigo, resultado=resultado, **base) == {"mae_rede": 1.5}, resultado


def test_etapa_6_a_faixa_nao_traz_os_caminhoes():
    ns = {"s": None, "cortes": None,
          "tabela_frota": lambda *a, **k: {0.80: {"cobertura": 0.8, "soma_alto": 2500.0, "caminhoes": 3}}}
    mudo(exec, celulas(6, "tabela_frota([0.80]"), ns)
    assert sorted(ns["faixa"]) == ["cobertura", "soma_alto"] and "linha" not in ns


def test_entrega_que_nao_vira_json_nao_apaga_a_anterior():
    with pasta():
        mudo(entrega.entregar, 2, {"n_cortes": 8})
        assert "Nada gravado" in mudo(entrega.entregar, 2, {"n_cortes": 9, "x": object()})
        assert entrega.ler_entrega(2) == {"n_cortes": 8}


def test_com_solucao_exige_a_solucao():
    with open(os.path.join(RAIZ, "Makefile"), encoding="utf-8") as fh:
        texto = fh.read()
    assert "testar-com-solucao: tem-solucao " in texto and "trilha/liga/gabarito.py" in texto


if __name__ == "__main__":
    falhas = 0
    for nome, teste in sorted(globals().items()):
        if not nome.startswith("test_"):
            continue
        try:
            teste()
            print("✅ %s" % nome)
        except Exception as e:      # noqa: BLE001
            falhas += 1
            print("❌ %s: %s: %s" % (nome, type(e).__name__, str(e).splitlines()[0] if str(e) else ""))
    raise SystemExit(1 if falhas else 0)
