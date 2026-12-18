# -*- coding: utf-8 -*-
"""Fase 348 — Calcular média ponderada por pesos com zip() em função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "notas": [80, 100],
        "pesos": [1, 3],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_pond(ns, ps) retornando sum(n * p for n, p in zip(ns, ps)) / sum(ps), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "notas": [80, 100],
        "pesos": [1, 3],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba round(media_pond(notas, pesos), 1) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 348,
    "titulo": "Média Ponderada",
    "conceito_logica": "Calcular soma ponderada dividida pela soma dos pesos em função",
    "boas_vindas_aria": "Fase 348: media_pond() dá mais influência para notas com peso maior.",
    "missoes": [
        {
            "titulo": "Criar media_pond(ns, ps) e calcular para notas e pesos",
            "objetivo": "Defina media_pond(ns, ps) retornando sum(n * p for n, p in zip(ns, ps)) / sum(ps), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir a soma de n * p pela soma de ps calcula a média ponderada."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média ponderada de notas = [80, 100] com pesos = [1, 3]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pond(vs, ws):\n    return sum(v * w for v, w in zip(vs, ws)) / sum(ws)\n\nprint(pond([50, 90], [1, 1]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_pond(ns, ps), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média ponderada calculada! Energia atual: {energia}.",
            "dicas": ["Retorne sum(n * p for n, p in zip(ns, ps)) / sum(ps) e chame print(media_pond(notas, pesos))."],
        },
        {
            "titulo": "Exibir media_pond(notas, pesos) arredondada em 1 casa",
            "objetivo": "Use print(round(media_pond(notas, pesos), 1)) para exibir o valor.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Arredondar com round(..., 1) deixa o resultado final limpo para exibição."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a média ponderada arredondada em 1 casa decimal."]},
                {"titulo": "Exemplo neutro", "exemplo": "def pond(vs, ws):\n    return sum(v * w for v, w in zip(vs, ws)) / sum(ws)\n\nprint(round(pond([50, 90], [1, 3]), 1))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba round(media_pond(notas, pesos), 1) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Média ponderada arredondada exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(round(media_pond(notas, pesos), 1))."],
        },
    ],
}
