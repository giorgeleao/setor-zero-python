# -*- coding: utf-8 -*-
"""Fase 396 — Selecionar elementos alternados com fatiamento [::2]."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "quadros": ["Q0", "Q1", "Q2", "Q3", "Q4"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba quadros[::2] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "quadros": ["Q0", "Q1", "Q2", "Q3", "Q4"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba quadros[1::2] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 396,
    "titulo": "Amostragem Alternada",
    "conceito_logica": "Extrair índices pares e ímpares de listas com fatiamento [::2] e [1::2]",
    "boas_vindas_aria": "Fase 396: fatiar com passo 2 reduz o volume de quadros sem perder a cadência.",
    "missoes": [
        {
            "titulo": "Exibir quadros em posições pares com quadros[::2]",
            "objetivo": "Use print(quadros[::2]) para exibir os quadros pares.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A fatia quadros[::2] começa em 0 e avança de 2 em 2."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione os quadros em índices pares de quadros."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "C", "D"]\nprint(xs[::2])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba quadros[::2] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Quadros pares exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print(quadros[::2])."],
        },
        {
            "titulo": "Exibir quadros em posições ímpares com quadros[1::2]",
            "objetivo": "Use print(quadros[1::2]) para exibir os quadros ímpares.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A fatia quadros[1::2] começa em 1 e avança de 2 em 2."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione os quadros em índices ímpares de quadros."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "C", "D"]\nprint(xs[1::2])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba quadros[1::2] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quadros ímpares exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print(quadros[1::2])."],
        },
    ],
}
