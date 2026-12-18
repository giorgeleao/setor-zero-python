# -*- coding: utf-8 -*-
"""Fase 442 — Calcular variação percentual entre anterior e atual em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "anterior": 100, "atual": 125}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina variacao_pct(ant, atu) retornando round(((atu - ant) / ant) * 100, 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "anterior": 100, "atual": 125}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba variacao_pct(anterior, atual) > 0 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 442,
    "titulo": "Delta Percentual",
    "conceito_logica": "Medir crescimento ou queda relativa com ((atu - ant) / ant) * 100",
    "boas_vindas_aria": "Fase 442: variacao_pct() mostra se o ciclo avançou ou recuou em relação ao anterior.",
    "missoes": [
        {
            "titulo": "Criar variacao_pct(ant, atu) e calcular de 100 para 125",
            "objetivo": "Defina variacao_pct(ant, atu) retornando round(((atu - ant) / ant) * 100, 1), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir (atu - ant) por ant e multiplicar por 100 calcula o delta percentual."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a variação de anterior = 100 para atual = 125."]},
                {"titulo": "Exemplo neutro", "exemplo": "def delta(a, b):\n    return round(((b - a) / a) * 100, 1)\n\nprint(delta(50, 60))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina variacao_pct(ant, atu), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Variação percentual calculada! Energia atual: {energia}.",
            "dicas": ["Retorne round(((atu - ant) / ant) * 100, 1) e chame print(variacao_pct(anterior, atual))."],
        },
        {
            "titulo": "Verificar se houve crescimento positivo (maior que 0)",
            "objetivo": "Use print(variacao_pct(anterior, atual) > 0) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar o delta com 0 confirma se a tendência foi de alta."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme se variacao_pct(anterior, atual) é maior que 0."]},
                {"titulo": "Exemplo neutro", "exemplo": "def delta(a, b):\n    return round(((b - a) / a) * 100, 1)\n\nprint(delta(50, 60) > 0)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba variacao_pct(anterior, atual) > 0 usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tendência positiva confirmada! Energia atual: {energia}.",
            "dicas": ["Escreva print(variacao_pct(anterior, atual) > 0)."],
        },
    ],
}
