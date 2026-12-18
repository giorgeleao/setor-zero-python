# -*- coding: utf-8 -*-
"""Fase 353 — Calcular diferenças par a par entre duas séries com zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "previsto": [100, 200, 150],
        "realizado": [90, 210, 150],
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
        "realizado": [90, 210, 150],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(1 for p, r in zip(previsto, realizado) if r >= p) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 353,
    "titulo": "Desvio por Par",
    "conceito_logica": "Comparar séries paralelas com zip() para calcular desvios e metas batidas",
    "boas_vindas_aria": "Fase 353: zip(previsto, realizado) alinha cada ciclo para medir o desvio exato.",
    "missoes": [
        {
            "titulo": "Calcular desvios r - p com zip(previsto, realizado)",
            "objetivo": "Use print([r - p for p, r in zip(previsto, realizado)]) para exibir os desvios.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A compreensão [r - p for p, r in zip(previsto, realizado)] mede a diferença de cada ciclo."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule os desvios entre previsto e realizado."]},
                {"titulo": "Exemplo neutro", "exemplo": "ps = [10, 20]\nrs = [12, 15]\nprint([r - p for p, r in zip(ps, rs)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [r - p for p, r in zip(previsto, realizado)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Desvios par a par calculados! Energia atual: {energia}.",
            "dicas": ["Escreva print([r - p for p, r in zip(previsto, realizado)])."],
        },
        {
            "titulo": "Contar quantos ciclos atenderam r >= p",
            "objetivo": "Use print(sum(1 for p, r in zip(previsto, realizado) if r >= p)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada par com r >= p contabiliza os ciclos dentro ou acima do previsto."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos ciclos cumpriram o previsto."]},
                {"titulo": "Exemplo neutro", "exemplo": "ps = [10, 20]\nrs = [12, 15]\nprint(sum(1 for p, r in zip(ps, rs) if r >= p))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for p, r in zip(previsto, realizado) if r >= p) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ciclos dentro do previsto contabilizados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for p, r in zip(previsto, realizado) if r >= p))."],
        },
    ],
}
