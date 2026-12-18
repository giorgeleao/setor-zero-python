# -*- coding: utf-8 -*-
"""Fase 445 — Calcular média ponderada entre dois valores em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "v1": 80, "p1": 3, "v2": 100, "p2": 1}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_pond(v1, p1, v2, p2) retornando (v1*p1 + v2*p2) / (p1 + p2), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "v1": 80, "p1": 3, "v2": 100, "p2": 1}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba p1 + p2 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 445,
    "titulo": "Peso Estratégico",
    "conceito_logica": "Calcular (v1*p1 + v2*p2) / (p1 + p2) em função",
    "boas_vindas_aria": "Fase 445: media_pond() dá mais influência ao indicador com maior peso.",
    "missoes": [
        {
            "titulo": "Criar media_pond(v1, p1, v2, p2) e calcular o índice",
            "objetivo": "Defina media_pond(v1, p1, v2, p2) retornando (v1 * p1 + v2 * p2) / (p1 + p2), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A média ponderada divide a soma dos produtos pela soma dos pesos."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o índice ponderado de v1 = 80 (peso 3) e v2 = 100 (peso 1)."]},
                {"titulo": "Exemplo neutro", "exemplo": "def mp(a, pa, b, pb):\n    return (a * pa + b * pb) / (pa + pb)\n\nprint(mp(60, 1, 100, 1))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_pond(v1, p1, v2, p2), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média ponderada calculada! Energia atual: {energia}.",
            "dicas": ["Retorne (v1 * p1 + v2 * p2) / (p1 + p2) e chame print(media_pond(v1, p1, v2, p2))."],
        },
        {
            "titulo": "Exibir a soma dos pesos p1 + p2",
            "objetivo": "Use print(p1 + p2) para exibir o denominador.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Conferir p1 + p2 valida o peso total aplicado no cálculo."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a soma de p1 e p2."]},
                {"titulo": "Exemplo neutro", "exemplo": "pa, pb = 2, 3\nprint(pa + pb)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba p1 + p2 usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma dos pesos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(p1 + p2)."],
        },
    ],
}
