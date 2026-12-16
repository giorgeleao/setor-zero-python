# -*- coding: utf-8 -*-
"""Fase 169 — Retornar múltiplos valores em tupla e desempacotar na chamada."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [15, 40, 25, 60]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que retorne (min(xs), max(xs)) e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [15, 40, 25, 60]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Desempacote o retorno da função em lo, hi e exiba lo e hi com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 169,
    "titulo": "Duplo Retorno",
    "conceito_logica": "Retornar tupla (minimo, maximo) de função e desempacotar variáveis",
    "boas_vindas_aria": "Fase 169: retornar uma tupla permite devolver mínimo e máximo de uma só vez.",
    "missoes": [
        {
            "titulo": "Criar extremos(xs) retornando (min(xs), max(xs))",
            "objetivo": "Defina extremos(xs) retornando (min(xs), max(xs)), chame com valores e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Separar valores por vírgula no return — como return min(xs), max(xs) — devolve uma tupla."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule mínimo e máximo de valores = [15, 40, 25, 60] em uma função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def limites(nums):\n    return min(nums), max(nums)\n\nprint(limites([3, 9, 1]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina extremos(xs), chame com valores e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tupla de extremos retornada! Energia atual: {energia}.",
            "dicas": ["Retorne min(xs), max(xs) na função e imprima extremos(valores)."],
        },
        {
            "titulo": "Desempacotar lo, hi = extremos(valores)",
            "objetivo": "Faça lo, hi = extremos(valores) e exiba lo e hi com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Desempacotar lo, hi = extremos(valores) atribui cada valor retornado a uma variável própria."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe o menor e o maior valor de valores em variáveis lo e hi."]},
                {"titulo": "Exemplo neutro", "exemplo": "def limites(nums):\n    return min(nums), max(nums)\n\nmn, mx = limites([3, 9, 1])\nprint(mn, mx)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote lo, hi = extremos(valores) e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valores desempacotados com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva lo, hi = extremos(valores) e chame print(lo, hi)."],
        },
    ],
}
