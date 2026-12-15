# -*- coding: utf-8 -*-
"""Fase 55 — Retornar estruturas ricas (dicionários ou tuplas) de funções."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "base": 50}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que retorne um dicionário (ex.: {'base': x, 'dobro': x * 2}) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [10, 20, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que retorne dois valores (tupla) e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 55,
    "titulo": "Pacote de Retorno",
    "conceito_logica": "Fazer funções retornarem dicionários ou tuplas com múltiplos dados",
    "boas_vindas_aria": "Fase 55: funções não devolvem apenas um número — podem retornar dicionários ou tuplas inteiras.",
    "missoes": [
        {
            "titulo": "Retornar dicionário de resumo em função",
            "objetivo": "Defina uma função que receba n, retorne um dicionário com chaves e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar um dicionário permite devolver vários dados nomeados de uma só vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Use base = 50 para gerar um resumo estruturado por meio de uma função."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def ficha(v):\n    return {"valor": v, "metade": v / 2}\n\nprint(ficha(10))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie a função que retorna um dicionário, chame com base e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Dicionário retornado pela função! Energia atual: {energia}.",
            "dicas": ["Use return {\"base\": n, \"dobro\": n * 2} dentro da função."],
        },
        {
            "titulo": "Retornar dois valores (tupla) em função",
            "objetivo": "Defina uma função que receba uma lista e retorne (min(lista), max(lista)) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Separar valores por vírgula após return devolve uma tupla com todos eles."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o mínimo e o máximo de valores = [10, 20, 30] em uma função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def extremos(nums):\n    return min(nums), max(nums)\n\nprint(extremos([2, 8]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com valores e mostre o retorno com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tupla retornada com sucesso! Energia atual: {energia}.",
            "dicas": ["Use return min(lista), max(lista) dentro da função."],
        },
    ],
}