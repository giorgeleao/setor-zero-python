# -*- coding: utf-8 -*-
"""Fase 339 — Combinar índice e valor com enumerate() em somas condicionais."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pacotes": [10, 20, 30, 40]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Some pacotes em índices pares com sum(v for i, v in enumerate(pacotes) if i % 2 == 0) e print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pacotes": [10, 20, 30, 40]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some pacotes em índices ímpares com sum(v for i, v in enumerate(pacotes) if i % 2 == 1) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 339,
    "titulo": "Paridade de Índice",
    "conceito_logica": "Somar elementos por paridade do índice usando enumerate() e % 2",
    "boas_vindas_aria": "Fase 339: i % 2 == 0 separa índices pares e i % 2 == 1 separa índices ímpares.",
    "missoes": [
        {
            "titulo": "Somar pacotes em índices pares (i % 2 == 0)",
            "objetivo": "Use print(sum(v for i, v in enumerate(pacotes) if i % 2 == 0)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A condição i % 2 == 0 filtra os elementos posicionados em índices pares (0, 2, ...)."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os pacotes nos índices pares de [10, 20, 30, 40]."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 10, 15, 20]\nprint(sum(v for i, v in enumerate(xs) if i % 2 == 0))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(v for i, v in enumerate(pacotes) if i % 2 == 0) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma dos índices pares calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(v for i, v in enumerate(pacotes) if i % 2 == 0))."],
        },
        {
            "titulo": "Somar pacotes em índices ímpares (i % 2 == 1)",
            "objetivo": "Use print(sum(v for i, v in enumerate(pacotes) if i % 2 == 1)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A condição i % 2 == 1 filtra os elementos posicionados em índices ímpares (1, 3, ...)."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os pacotes nos índices ímpares de [10, 20, 30, 40]."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 10, 15, 20]\nprint(sum(v for i, v in enumerate(xs) if i % 2 == 1))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(v for i, v in enumerate(pacotes) if i % 2 == 1) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma dos índices ímpares calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(v for i, v in enumerate(pacotes) if i % 2 == 1))."],
        },
    ],
}
