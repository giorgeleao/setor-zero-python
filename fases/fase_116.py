# -*- coding: utf-8 -*-
"""Fase 116 — Retornar mais de um valor em tupla a partir de uma função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [30, 80, 50, 90]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que retorne (minimo, maximo) de uma lista, chame com leituras e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [30, 80, 50, 90]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Desempacote os dois valores retornados pela função e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 116,
    "titulo": "Retorno Duplo",
    "conceito_logica": "Retornar tuplas de múltiplos valores em funções e desempacotá-las",
    "boas_vindas_aria": "Fase 116: uma função pode devolver dois ou mais valores juntos e você desempacota na chamada.",
    "missoes": [
        {
            "titulo": "Retornar (minimo, maximo) em função",
            "objetivo": "Defina extremos(lista) retornando min(lista), max(lista), chame com leituras e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Escrever return a, b em Python devolve uma tupla com os dois valores de uma vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Obtenha o menor e o maior valor de leituras = [30, 80, 50, 90]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def limites(xs):\n    return min(xs), max(xs)\n\nprint(limites([4, 9, 2]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função que retorna menor e maior, chame com leituras e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tupla de extremos retornada! Energia atual: {energia}.",
            "dicas": ["Use return min(lista), max(lista) dentro da função."],
        },
        {
            "titulo": "Desempacotar retorno duplo em duas variáveis",
            "objetivo": "Faça menor, maior = extremos(leituras) e exiba menor e maior com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Receber o retorno em menor, maior = func(...) já separa cada valor em sua própria variável."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe o mínimo e o máximo de leituras em variáveis próprias e exiba ambos."]},
                {"titulo": "Exemplo neutro", "exemplo": "def limites(xs):\n    return min(xs), max(xs)\n\nlo, hi = limites([4, 9, 2])\nprint(lo, hi)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote o retorno em duas variáveis e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Retorno duplo desempacotado! Energia atual: {energia}.",
            "dicas": ["Atribua duas variáveis à chamada da função e imprima com print()."],
        },
    ],
}