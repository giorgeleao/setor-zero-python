# -*- coding: utf-8 -*-
"""Fase 249 — Selecionar e somar elementos em índices pares com enumerate()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [10, 99, 20, 88, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [val for idx, val in enumerate(sinais) if idx % 2 == 0] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [10, 99, 20, 88, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some os valores nos índices pares com sum(val for idx, val in enumerate(sinais) if idx % 2 == 0) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 249,
    "titulo": "Índices Pares",
    "conceito_logica": "Filtrar e somar elementos cuja posição (índice) é par usando enumerate()",
    "boas_vindas_aria": "Fase 249: testar idx % 2 == 0 com enumerate() isola apenas os elementos nas posições pares.",
    "missoes": [
        {
            "titulo": "Listar valores de sinais em índices pares (idx % 2 == 0)",
            "objetivo": "Use print([val for idx, val in enumerate(sinais) if idx % 2 == 0]) para exibir os valores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com enumerate(sinais), idx % 2 == 0 seleciona os elementos nos índices 0, 2, 4..."]},
                {"titulo": "História e contexto", "paragrafos": ["Extraia de sinais = [10, 99, 20, 88, 30] os valores com índice par."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [3, 7, 5, 9]\nprint([v for i, v in enumerate(xs) if i % 2 == 0])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [val for idx, val in enumerate(sinais) if idx % 2 == 0] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Valores em índices pares listados! Energia atual: {energia}.",
            "dicas": ["Escreva print([val for idx, val in enumerate(sinais) if idx % 2 == 0])."],
        },
        {
            "titulo": "Somar valores de sinais em índices pares (idx % 2 == 0)",
            "objetivo": "Use print(sum(val for idx, val in enumerate(sinais) if idx % 2 == 0)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar a expressão filtrada para sum() soma apenas os elementos das posições pares."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma dos valores nos índices pares de sinais."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [3, 7, 5, 9]\nprint(sum(v for i, v in enumerate(xs) if i % 2 == 0))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(val for idx, val in enumerate(sinais) if idx % 2 == 0) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma dos índices pares calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(val for idx, val in enumerate(sinais) if idx % 2 == 0))."],
        },
    ],
}
