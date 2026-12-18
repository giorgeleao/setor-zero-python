# -*- coding: utf-8 -*-
"""Fase 415 — Calcular valor ajustado por percentual em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "custo": 200, "pct": 15}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina aplicar_reducao(val, pct) retornando round(val * (1 - pct / 100), 2), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "custo": 200, "pct": 15}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba custo - aplicar_reducao(custo, pct) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 415,
    "titulo": "Redução de Custo",
    "conceito_logica": "Aplicar redução percentual com round(val * (1 - pct / 100), 2) em função",
    "boas_vindas_aria": "Fase 415: aplicar_reducao() calcula o custo final após economia percentual.",
    "missoes": [
        {
            "titulo": "Criar aplicar_reducao(val, pct) e calcular custo com 15%",
            "objetivo": "Defina aplicar_reducao(val, pct) retornando round(val * (1 - pct / 100), 2), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Multiplicar por (1 - pct / 100) aplica a redução percentual mantendo o valor final."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule custo = 200 reduzido em pct = 15%."]},
                {"titulo": "Exemplo neutro", "exemplo": "def reduz(v, p):\n    return round(v * (1 - p / 100), 2)\n\nprint(redu(100, 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina aplicar_reducao(val, pct), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Custo reduzido calculado! Energia atual: {energia}.",
            "dicas": ["Retorne round(val * (1 - pct / 100), 2) e chame print(aplicar_reducao(custo, pct))."],
        },
        {
            "titulo": "Exibir a economia absoluta obtida na operação",
            "objetivo": "Use print(custo - aplicar_reducao(custo, pct)) para exibir a economia.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Subtrair o valor reduzido do original revela o ganho direto em unidades."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quanto foi economizado em custo."]},
                {"titulo": "Exemplo neutro", "exemplo": "def reduz(v, p):\n    return round(v * (1 - p / 100), 2)\n\nprint(100 - reduz(100, 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba custo - aplicar_reducao(custo, pct) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Economia exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(custo - aplicar_reducao(custo, pct))."],
        },
    ],
}
