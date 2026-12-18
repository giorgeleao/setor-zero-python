# -*- coding: utf-8 -*-
"""Fase 214 — Retornar dois valores em tupla de uma função e desempacotar."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [20, 50, 80]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que retorne (min(xs), max(xs)), chame com valores e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [20, 50, 80]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Desempacote o retorno em lo, hi e exiba hi - lo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 214,
    "titulo": "Par Extremo",
    "conceito_logica": "Retornar tupla (minimo, maximo) de função e desempacotar variáveis na chamada",
    "boas_vindas_aria": "Fase 214: retornar uma tupla permite entregar dois indicadores de uma só vez e desempacotá-los na chamada.",
    "missoes": [
        {
            "titulo": "Criar extremos(xs) retornando (min(xs), max(xs))",
            "objetivo": "Defina extremos(xs) retornando (min(xs), max(xs)), chame com valores e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar (min(xs), max(xs)) empacota o menor e o maior valor da lista em uma tupla."]},
                {"titulo": "História e contexto", "paragrafos": ["Obtenha o menor e o maior valor de valores = [20, 50, 80] por meio de função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def min_max(nums):\n    return (min(nums), max(nums))\n\nprint(min_max([5, 15, 10]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina extremos(xs), chame com valores e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tupla de extremos retornada pela função! Energia atual: {energia}.",
            "dicas": ["Retorne (min(xs), max(xs)) na função e imprima extremos(valores)."],
        },
        {
            "titulo": "Desempacotar lo, hi de extremos(valores) e exibir hi - lo",
            "objetivo": "Faça lo, hi = extremos(valores) e exiba print(hi - lo).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Atribuir a lo, hi = extremos(valores) separa os dois elementos da tupla em variáveis próprias."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a amplitude hi - lo a partir dos extremos de valores."]},
                {"titulo": "Exemplo neutro", "exemplo": "def min_max(nums):\n    return (min(nums), max(nums))\n\na, b = min_max([5, 15, 10])\nprint(b - a)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote lo, hi = extremos(valores) e imprima hi - lo com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Amplitude calculada após desempacotamento! Energia atual: {energia}.",
            "dicas": ["Faça lo, hi = extremos(valores) e chame print(hi - lo)."],
        },
    ],
}
