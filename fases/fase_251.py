# -*- coding: utf-8 -*-
"""Fase 251 — Desempacotar tuplas dentro de listas em laços for."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [("R1", (10, 20)), ("R2", (30, 15))],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Percorra rotas com for cod, (a, b) in rotas: e exiba cod e a + b com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": [("R1", (10, 20)), ("R2", (30, 15))],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some todos os totais a + b das rotas com sum(a + b for _, (a, b) in rotas) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 251,
    "titulo": "Tuplas Aninhadas",
    "conceito_logica": "Desempacotar estruturas aninhadas (cod, (a, b)) em laços e expressões",
    "boas_vindas_aria": "Fase 251: desempacotar (a, b) direto no for evita índices repetidos em tuplas internas.",
    "missoes": [
        {
            "titulo": "Exibir código e soma interna de cada rota",
            "objetivo": "Use for cod, (a, b) in rotas: e exiba print(cod, a + b).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O padrão cod, (a, b) extrai o código e já separa os dois números da tupla interna."]},
                {"titulo": "História e contexto", "paragrafos": ["Para cada rota em rotas = [(\"R1\", (10, 20)), (\"R2\", (30, 15))], mostre o código e a soma a + b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pares = [("A", (2, 3)), ("B", (4, 5))]\nfor nome, (x, y) in pares:\n    print(nome, x + y)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra rotas com for cod, (a, b) in rotas: e imprima cod, a + b com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tuplas aninhadas desempacotadas! Energia atual: {energia}.",
            "dicas": ["Use for cod, (a, b) in rotas: e chame print(cod, a + b)."],
        },
        {
            "titulo": "Somar todos os valores internos a + b de rotas",
            "objetivo": "Use print(sum(a + b for _, (a, b) in rotas)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar _ para o código ignora o rótulo e soma apenas a + b de cada entrada."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma geral de a + b em todas as rotas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pares = [("A", (2, 3)), ("B", (4, 5))]\nprint(sum(x + y for _, (x, y) in pares))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(a + b for _, (a, b) in rotas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma geral das rotas calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(a + b for _, (a, b) in rotas))."],
        },
    ],
}
