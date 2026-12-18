# -*- coding: utf-8 -*-
"""Fase 229 — Calcular acréscimos e descontos percentuais via função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 200, "pct": 15}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que calcule valor + (valor * pct / 100), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 200, "pct": 15}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que calcule valor - (valor * pct / 100), chame e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 229,
    "titulo": "Ajuste Percentual",
    "conceito_logica": "Calcular acréscimo e desconto percentuais encapsulados em funções",
    "boas_vindas_aria": "Fase 229: isolar o cálculo percentual em funções evita errar parênteses e divisões por 100.",
    "missoes": [
        {
            "titulo": "Calcular acréscimo percentual valor + (valor * pct / 100) em função",
            "objetivo": "Defina acrescer(v, p) retornando v + (v * p / 100), chame com valor e pct e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A parcela v * p / 100 representa p por cento de v; somá-la a v aplica o acréscimo."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique pct = 15% de acréscimo sobre valor = 200 usando função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def mais_pct(x, perc):\n    return x + (x * perc / 100)\n\nprint(mais_pct(100, 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina acrescer(v, p), chame com valor e pct e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Acréscimo percentual calculado! Energia atual: {energia}.",
            "dicas": ["Retorne v + (v * p / 100) e chame print(acrescer(valor, pct))."],
        },
        {
            "titulo": "Calcular desconto percentual valor - (valor * pct / 100) em função",
            "objetivo": "Defina descontar(v, p) retornando v - (v * p / 100), chame com valor e pct e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Subtrair v * p / 100 de v aplica o desconto percentual solicitado."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique pct = 15% de desconto sobre valor = 200 usando função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def menos_pct(x, perc):\n    return x - (x * perc / 100)\n\nprint(menos_pct(100, 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina descontar(v, p), chame com valor e pct e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Desconto percentual calculado! Energia atual: {energia}.",
            "dicas": ["Retorne v - (v * p / 100) e chame print(descontar(valor, pct))."],
        },
    ],
}
