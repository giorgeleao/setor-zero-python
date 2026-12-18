# -*- coding: utf-8 -*-
"""Fase 459 — Calcular diferenças entre previsto e realizado com zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "previsto": [100, 200, 150],
        "realizado": [90, 220, 150],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [r - p for p, r in zip(previsto, realizado)] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "previsto": [100, 200, 150],
        "realizado": [90, 220, 150],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(r - p for p, r in zip(previsto, realizado)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 459,
    "titulo": "Saldo de Execução",
    "conceito_logica": "Subtrair séries paralelas com zip() para medir saldo por etapa",
    "boas_vindas_aria": "Fase 459: r - p mostra onde o realizado superou ou ficou abaixo do previsto.",
    "missoes": [
        {
            "titulo": "Calcular o saldo r - p para cada etapa",
            "objetivo": "Use print([r - p for p, r in zip(previsto, realizado)]) para exibir os saldos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Desempacotar (p, r) em zip(previsto, realizado) calcula a diferença etapa por etapa."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule realizado - previsto para cada posição."]},
                {"titulo": "Exemplo neutro", "exemplo": "p = [10, 20]\nr = [12, 18]\nprint([b - a for a, b in zip(p, r)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [r - p for p, r in zip(previsto, realizado)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Saldos por etapa exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([r - p for p, r in zip(previsto, realizado)])."],
        },
        {
            "titulo": "Somar o saldo acumulado de todas as etapas",
            "objetivo": "Use print(sum(r - p for p, r in zip(previsto, realizado))) para exibir o saldo total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar r - p consolida o ganho ou déficit líquido do ciclo."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de realizado - previsto."]},
                {"titulo": "Exemplo neutro", "exemplo": "p = [10, 20]\nr = [12, 18]\nprint(sum(b - a for a, b in zip(p, r)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(r - p for p, r in zip(previsto, realizado)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Saldo acumulado calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(r - p for p, r in zip(previsto, realizado)))."],
        },
    ],
}
