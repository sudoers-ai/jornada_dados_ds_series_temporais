# -*- coding: utf-8 -*-
"""
A sua entrega de cada etapa: um arquivo em resultados/NN.json.

O notebook calcula e chama entregar(etapa, {...}); a prova (make conferir e=N)
le o arquivo e compara com o numero de referencia. Sem a entrega, a prova
reprova - e por isso que nenhuma etapa passa so por subir o ambiente.
"""
import json
import os

from liga.nucleo import C, F, RAIZ, V

PASTA = os.path.join(RAIZ, "resultados")


def _caminho(etapa):
    return os.path.join(PASTA, "%02d.json" % int(etapa))


def _para_json(o):
    """Os tipos do numpy (numero, True/False, lista) viram os tipos comuns do Python."""
    if hasattr(o, "tolist"):
        return o.tolist()
    raise TypeError(type(o).__name__)


def entregar(etapa, dados):
    """Grava a sua entrega da etapa (um dicionario com os numeros que voce achou)."""
    try:       # o texto inteiro antes: ou grava tudo, ou a entrega anterior fica como estava
        texto = json.dumps(dados, ensure_ascii=False, indent=2, sort_keys=True, default=_para_json) + "\n"
    except (TypeError, ValueError):
        print("Nada gravado: a entrega aceita so numeros, textos, True/False e listas. "
              "O que voce ja tinha entregado continua valendo.")
        return None
    os.makedirs(PASTA, exist_ok=True)
    with open(_caminho(etapa) + ".novo", "w", encoding="utf-8") as fh:
        fh.write(texto)
    os.replace(_caminho(etapa) + ".novo", _caminho(etapa))
    print("%s✅%s entrega da etapa %d gravada em resultados/%02d.json" % (V, F, int(etapa), int(etapa)))
    for k, v in sorted(dados.items()):
        print("   %s%s%s = %s" % (C, k, F, v))
    return dados


def ler_entrega(etapa):
    """A sua entrega da etapa, ou None se ainda nao existe."""
    try:
        with open(_caminho(etapa), encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def apagar(etapa):
    caminho = _caminho(etapa)
    if os.path.exists(caminho):
        os.remove(caminho)
        print("%s✅%s entrega da etapa %d apagada. Rode o notebook de novo para refazer." % (V, F, int(etapa)))
    else:
        print("A etapa %d ainda nao tinha entrega." % int(etapa))
