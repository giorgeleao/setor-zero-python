# -*- coding: utf-8 -*-
"""Fase 495 — Calcular raiz/média simples de produto em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "a": 4, "b": 9}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_geo(a, b) retornando (a * b) ** 0.5, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "a": 4, "b": 9}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a * b com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 495,
    "titulo": "Equilíbrio Geométrico",
    "conceito_logica": "Calcular (a * b) ** 0.5 em função para harmonizar grandezas",
    "boas_vindas_aria": "Fase 495: media_geo() equilibra dois fatores multiplicativos antes do selo final.",
    "missoes": [
        {
            "titulo": "Criar media_geo(a, b) e calcular para 4 e 9",
            "objetivo": "Defina media_geo(a, b) retornando (a * b) ** 0.5, chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Elevar o produto a ** 0.5 calcula a média geométrica de dois números."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média geométrica entre a = 4 e b = 9."]},
                {"titulo": "Exemplo neutro", "exemplo": "def mg(x, y):\n    return (x * y) ** 0.5\n\nprint(mg(2, 8))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_geo(a, b), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média geométrica calculada! Energia atual: {energia}.",
            "dicas": ["Retorne (a * b) ** 0.5 e chame print(media_geo(a, b))."],
        },
        {
            "titulo": "Exibir o produto a * b",
            "objetivo": "Use print(a * b) para exibir o produto.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Conferir a * b valida o radicando antes da raiz quadrada."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o produto de a = 4 por b = 9."]},
                {"titulo": "Exemplo neutro", "exemplo": "x, y = 2, 8\nprint(x * y)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba a * b usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Produto exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(a * b)."],
        },
    ],
}
