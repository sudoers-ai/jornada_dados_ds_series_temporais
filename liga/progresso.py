# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.conferir import conferiu
from liga.entrega import ler_entrega
from liga.etapas import ETAPAS
from liga.nucleo import A, C, F, N, V


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    for n, nome, _ in ETAPAS:
        if conferiu(n):
            feitas += 1
            estado = "%s✅ concluida%s" % (V, F)
        elif ler_entrega(n) is not None:
            estado = "%s⚠️  com pendencias: make conferir e=%d%s" % (A, n, F)
        else:
            estado = "%s⏳ a fazer%s" % (C, F)
        print("  Etapa %d  %-22s %s" % (n, nome, estado))
    total = len(ETAPAS)
    print()
    print("  %s  %d de %d etapas concluidas" % ("█" * feitas + "░" * (total - feitas), feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Siga para os desafios: desafios/desafios.md%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
