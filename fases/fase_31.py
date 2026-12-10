# -*- coding: utf-8 -*-
"""Fase 31 - Ordenação de Três Valores."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para comparar e ordenar a, b e c em ordem crescente."
    if env.get("a") != 10 or env.get("b") != 25 or env.get("c") != 40:
        return "Com a = 40, b = 10 e c = 25, ao final a deve ser 10, b deve ser 25 e c deve ser 40."
    if saida.strip() != "10 25 40":
        return "Exibe a, b e c em ordem crescente com print(a, b, c)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para ordenar x, y e z em ordem crescente."
    if env.get("x") != 15 or env.get("y") != 30 or env.get("z") != 60:
        return "Com x = 30, y = 60 e z = 15, ao final x deve ser 15, y deve ser 30 e z deve ser 60."
    if saida.strip() != "15 30 60":
        return "Exibe x, y e z com print(x, y, z)."
    return None


FASE = {
    "numero": 31,
    "titulo": "Sequência Ordenada",
    "boas_vindas_aria": "Para calibrar os canais da cidade, vamos colocar três leituras em ordem crescente do menor para o maior.",
    "missoes": [
        {
            "titulo": "Três Canais em Ordem",
            "objetivo": "Com a = 40, b = 10 e c = 25, organiza os valores com if e trocas de variáveis para que fiquem em ordem crescente (10, 25, 40) e exibe print(a, b, c).",
            "secoes": [
                {
                    "titulo": "Trocar dois valores com variável auxiliar",
                    "paragrafos": [
                        "Quando um número vem antes de outro que é menor, podemos guardar um deles em uma variável auxiliar temp para não perder o valor durante a troca.",
                    ],
                    "exemplo": "p = 20\nq = 5\nif p > q:\n    temp = p\n    p = q\n    q = temp",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "a": 40, "b": 10, "c": 25},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Canais ordenados com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Compara pares de variáveis com if e usa uma variável auxiliar (como temp) para trocar valores sem apagar nenhum.",
                "Garante que o menor fique na primeira variável, o do meio na segunda e o maior na terceira.",
                "Finaliza exibindo print(a, b, c) fora dos ifs.",
            ],
        },
        {
            "titulo": "Alinhamento de Frequências",
            "objetivo": "Com x = 30, y = 60 e z = 15, ordena em ordem crescente (15, 30, 60) e exibe print(x, y, z).",
            "secoes": [
                {
                    "titulo": "Comparando todos os pares necessários",
                    "paragrafos": [
                        "Testar os pares de variáveis garante que o menor suba para o início e o maior desça para o fim.",
                    ],
                    "exemplo": "u = 12\nv = 8\nif u > v:\n    aux = u\n    u = v\n    v = aux",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "x": 30, "y": 60, "z": 15},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Frequências alinhadas na rede! Energia atual: {energia}.",
            "dicas": [
                "Compara x com y, x com z e y com z usando if.",
                "Usa uma variável auxiliar (como aux) sempre que precisar trocar dois valores.",
                "Exibe print(x, y, z) ao final.",
            ],
        },
    ],
}