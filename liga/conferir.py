# -*- coding: utf-8 -*-
"""
A prova de cada etapa.

    make conferir e=3        (no terminal)
    conferir(3)              (no notebook)
    make conferir            (todas)

A conferencia le a SUA entrega (resultados/NN.json), gravada pelo notebook, e
compara com o numero de referencia (liga/referencia.json). Como a serie e
determinista e as sementes e as threads sao fixas, cada etapa tem um numero
certo: se o seu for diferente, algo no caminho nao e o que o roteiro pede - e
a prova da uma pista. Sem a entrega, a prova reprova: nenhuma etapa passa so
por subir o ambiente.
"""
import json
import os
import sys

from liga.entrega import ler_entrega
from liga.etapas import ETAPAS, notebook, pasta
from liga.nucleo import A, C, F, N, R, RAIZ, V

TOL_MAE = 1.0      # kg
TOL_SARIMA = 3.0   # kg: o ajuste do SARIMA nao converge igual em toda maquina
TOL_COB = 0.03     # cobertura
_REF = None

PISTAS = {
    1: "o MAE sai do backtesting nos 8 cortes: naive repete o ultimo dia, "
       "sazonal repete a semana anterior, media_movel repete a media de 7 dias",
    2: "sao 8 janelas que crescem no tempo, cada uma prevendo os 7 dias seguintes; "
       "nenhuma pode comecar antes ou junto do fim do treino",
    3: "releia a secao 3.1 do notebook: os termos de cada parte e o periodo, ajustados a cada corte",
    4: "GradientBoosting (random_state=42) sobre tres defasagens semanais, "
       "a media movel defasada e o calendario, nos MESMOS cortes",
    5: "MLPRegressor (random_state=42) com StandardScaler, sobre os mesmos atributos e cortes",
    6: "a faixa do SARIMA no nivel 0,80; a cobertura e a fracao de dias de teste dentro da faixa, "
       "e os caminhoes saem do limite superior da semana seguinte dividido por 1200 kg",
}


def referencia():
    global _REF
    if _REF is None:
        caminho = os.path.join(RAIZ, "liga", "referencia.json")
        with open(caminho, encoding="utf-8") as fh:
            _REF = json.load(fh)
    return _REF


class _Relatorio:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, texto):
        self.linhas.append("  %s✅%s %s" % (V, F, texto))

    def erro(self, texto, *detalhes):
        self.pend.append(texto)
        self.linhas.append("  %s❌%s %s" % (R, F, texto))
        for d in detalhes:
            self.linhas.append("       %s" % d)


def _n(v):
    return ("%.2f" % v).replace(".", ",") if isinstance(v, float) else str(v)


def _perto(a, b, tol):
    try:
        return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError):
        return False


def _compara_mae(rel, entrega, ref, chave, rotulo, tol=TOL_MAE):
    if chave not in entrega:
        rel.erro("falta %s na entrega" % chave)
    elif _perto(entrega[chave], ref[chave], tol):
        rel.ok("%s = %s kg, como esperado" % (rotulo, _n(float(entrega[chave]))))
    else:
        rel.erro("%s = %s kg: não confere" % (rotulo, _n(float(entrega.get(chave, 0)))))


def _conferir_etapa(n):
    rel = _Relatorio()
    entrega = ler_entrega(n)
    if entrega is None:
        rel.erro("a etapa %d ainda nao foi entregue (resultados/%02d.json nao existe)" % (n, n),
                 "abra %s, preencha a célula «Sua vez» e rode o notebook até o fim" % notebook(n))
        return rel
    ref = referencia()[str(n)]

    if n == 1:
        for chave, rotulo in [("mae_naive", "naive"), ("mae_sazonal", "sazonal"),
                              ("mae_media_movel", "media movel")]:
            _compara_mae(rel, entrega, ref, chave, rotulo)
        if not rel.pend:
            rel.ok("o baseline a bater e o sazonal (%s kg): e ele que as proximas etapas precisam vencer"
                   % _n(float(ref["mae_sazonal"])))
    elif n == 2:
        for chave in ("n_cortes", "horizonte"):
            if entrega.get(chave) != ref[chave]:
                rel.erro("%s = %s: não confere" % (chave, entrega.get(chave)))
            else:
                rel.ok("%s = %s" % (chave, ref[chave]))
        if entrega.get("usa_futuro") is True:
            rel.erro("algum corte usa o futuro: o teste nao pode comecar antes do fim do treino")
        if entrega.get("cortes") != ref["cortes"]:
            rel.erro("os cortes nao batem com os esperados",
                     "cada corte treina ate um dia e preve os 7 seguintes, a janela crescendo no tempo")
        elif entrega.get("usa_futuro") is False:
            rel.ok("os %d cortes avancam no tempo e nenhum usa o futuro" % ref["n_cortes"])
        # "dias_de_treino" so e gravado a partir desta versao: quem ja concluiu continua concluido
        if "dias_de_treino" in entrega:
            if entrega["dias_de_treino"] == ref["dias_de_treino"]:
                rel.ok("a janela de treino cresce como deve, do primeiro ao ultimo corte")
            else:
                rel.erro("dias_de_treino = %s: não confere" % entrega["dias_de_treino"],
                         "conte do primeiro dia da serie ate o fim do treino, com os dois; primeiro e ultimo corte")
    elif n == 3:
        _compara_mae(rel, entrega, ref, "mae_sarima", "SARIMA", TOL_SARIMA)
        if entrega.get("order") != ref["order"] or entrega.get("seasonal_order") != ref["seasonal_order"]:
            rel.erro("a configuracao do SARIMA nao e a que o notebook descreve",
                     "releia a secao 3.1 e confira order e seasonal_order")
        sazonal = referencia()["1"]["mae_sazonal"]
        if "mae_sarima" in entrega and float(entrega["mae_sarima"]) < sazonal:
            rel.ok("o SARIMA (%s kg) ficou abaixo do baseline sazonal (%s kg)"
                   % (_n(float(entrega["mae_sarima"])), _n(float(sazonal))))
        elif "mae_sarima" in entrega:
            rel.erro("o SARIMA nao ficou abaixo do baseline sazonal (%s kg): reveja a configuracao"
                     % _n(float(sazonal)))
    elif n == 4:
        _compara_mae(rel, entrega, ref, "mae_boosting", "boosting")
        if "lags" in entrega:    # gravado so a partir desta versao
            if isinstance(entrega["lags"], list) and sorted(map(str, entrega["lags"])) == sorted(map(str, ref["lags"])):
                rel.ok("as tres defasagens sao as que o notebook descreve")
            else:
                rel.erro("as defasagens %s nao sao as que o notebook descreve" % entrega["lags"])
    elif n == 5:
        _compara_mae(rel, entrega, ref, "mae_rede", "rede")
        if not rel.pend:
            rel.linhas.append("  %sa rede entra na mesma tabela de comparacao, mesmo que nao seja a melhor.%s"
                              % (C, F))
    elif n == 6:
        for chave in ("nivel", "capacidade_kg", "caminhoes"):
            if entrega.get(chave) != ref[chave]:
                rel.erro("%s = %s: não confere" % (chave, entrega.get(chave)))
            else:
                rel.ok("%s = %s" % (chave, ref[chave]))
        if "cobertura" not in entrega:
            rel.erro("falta a cobertura na entrega")
        elif _perto(entrega["cobertura"], ref["cobertura"], TOL_COB):
            cob = float(entrega["cobertura"])
            if cob >= float(ref["nivel"]) - TOL_COB:
                rel.ok("a faixa cobriu %d%% dos dias de teste, no nivel prometido de %d%%"
                       % (round(cob * 100), round(float(ref["nivel"]) * 100)))
            else:
                rel.erro("a faixa cobriu so %d%% dos dias, abaixo do nivel de %d%%"
                         % (round(cob * 100), round(float(ref["nivel"]) * 100)))
        else:
            rel.erro("cobertura = %s: não confere" % entrega["cobertura"])

    if rel.pend and n in PISTAS:
        rel.linhas.append("       %sconfira: %s%s" % (C, PISTAS[n], F))
    return rel


def conferir(etapa=None):
    """Confere uma etapa (ou todas) e mostra o relatorio."""
    conferiu(etapa, silencioso=False)


def conferiu(etapa=None, silencioso=True):
    if etapa in (None, "", "todas"):
        return all([conferiu(n, silencioso) for n, _, _ in ETAPAS])
    try:
        etapa = int(etapa)
        assert 1 <= etapa <= len(ETAPAS)
    except (ValueError, AssertionError):
        print("%s❌ Nao conheco a etapa '%s'.%s Use um numero de 1 a %d." % (R, etapa, F, len(ETAPAS)))
        return False
    rel = _conferir_etapa(etapa)
    if not silencioso:
        print()
        print("%sConferindo a etapa %d%s  %s(%s)%s" % (N, etapa, F, C, ETAPAS[etapa - 1][1], F))
        print()
        print("\n".join(rel.linhas))
        print()
        if rel.pend:
            print("%s❌ %d pendencia(s) na etapa %d.%s Corrija e confira de novo."
                  % (R, len(rel.pend), etapa, F))
            print("   %sRoteiro: %s/README.md%s" % (C, pasta(etapa), F))
            print("   %s🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
                  "resolve. Leia o «Se deu errado» da etapa, rode make conferir e=%d para ver o que falta e peça "
                  "ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado "
                  "ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde "
                  "com uma dica enigmática, nunca com a resposta pronta.%s" % (C, etapa, F))
        else:
            print("%s✅ Etapa %d concluida!%s" % (V, etapa, F))
        print()
    return not rel.pend


def main():
    return 0 if conferiu(sys.argv[1] if len(sys.argv) > 1 else "todas", silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
