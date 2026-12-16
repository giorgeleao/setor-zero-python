# -*- coding: utf-8 -*-
"""Fase 177 — Gerar sequências transformadas com range() e list comprehension."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "n": 4}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Gere os quadrados de 1 até n ([i ** 2 for i in range(1, n + 1)]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "base": 5, "qtd": 4}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Gere os qtd primeiros múltiplos de base ([base * i for i in range(1, qtd + 1)]) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 177,
    "titulo": "Série Gerada",
    "conceito_logica": "Produzir séries matemáticas com range(1, k + 1) e list comprehension",
    "boas_vindas_aria": "Fase 177: range(1, n + 1) percorre de 1 até n incluído para gerar séries sob medida.",
    "missoes": [
        {
            "titulo": "Gerar quadrados de 1 até n com list comprehension",
            "objetivo": "Use print([i ** 2 for i in range(1, n + 1)]) para exibir a sequência.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar range(1, n + 1) inclui o valor n no final, e i ** 2 calcula o quadrado de cada i."]},
                {"titulo": "História e contexto", "paragrafos": ["Com n = 4, gere os quadrados dos números de 1 até 4."]},
                {"titulo": "Exemplo neutro", "exemplo": "k = 3\nprint([x ** 2 for x in range(1, k + 1)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [i ** 2 for i in range(1, n + 1)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Série de quadrados gerada! Energia atual: {energia}.",
            "dicas": ["Escreva print([i ** 2 for i in range(1, n + 1)])."],
        },
        {
            "titulo": "Gerar os qtd primeiros múltiplos de base",
            "objetivo": "Use print([base * i for i in range(1, qtd + 1)]) para exibir os múltiplos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Multiplicar base por i de 1 até qtd gera a sequência de múltiplos em ordem."]},
                {"titulo": "História e contexto", "paragrafos": ["Com base = 5 e qtd = 4, gere os 4 primeiros múltiplos de 5."]},
                {"titulo": "Exemplo neutro", "exemplo": "m = 3\nqt = 3\nprint([m * i for i in range(1, qt + 1)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [base * i for i in range(1, qtd + 1)] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Múltiplos gerados com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print([base * i for i in range(1, qtd + 1)])."],
        },
    ],
}
