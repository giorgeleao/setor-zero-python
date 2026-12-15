# -*- coding: utf-8 -*-
"""Fase 101 — Abertura da Cidade 03: acessar e percorrer listas de listas (matrizes)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cidade": "Cidade 03",
        "grade": [
            [10, 20, 30],
            [40, 50, 60],
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Acesse um elemento da matriz grade usando dois índices (ex.: grade[1][2]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "grade": [
            [10, 20, 30],
            [40, 50, 60],
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some todos os valores da matriz grade (ex.: sum(sum(linha) for linha in grade)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 101,
    "titulo": "Malha da Cidade 03",
    "conceito_logica": "Navegar em listas de listas (matrizes) usando dois índices [linha][coluna]",
    "boas_vindas_aria": "Fase 101: bem-vindo à Cidade 03! Aqui vamos dominar estruturas em grade, tabelas e agrupamentos.",
    "missoes": [
        {
            "titulo": "Ler célula específica da matriz grade",
            "objetivo": "Use print(grade[1][2]) para acessar o último elemento da segunda linha.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma lista de listas funciona como uma tabela: grade[linha][coluna] acessa a linha e depois a coluna."]},
                {"titulo": "História e contexto", "paragrafos": ["A malha energética da Cidade 03 está organizada em grade = [[10, 20, 30], [40, 50, 60]]."]},
                {"titulo": "Exemplo neutro", "exemplo": "tabela = [[1, 2], [3, 4]]\nprint(tabela[1][0])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba grade[1][2] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Célula da malha lida com precisão! Energia atual: {energia}.",
            "dicas": ["O índice 1 é a segunda linha e o índice 2 é o terceiro item dela."],
        },
        {
            "titulo": "Somar todos os valores da matriz grade",
            "objetivo": "Use print(sum(sum(linha) for linha in grade)) para somar toda a malha.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar sum() em cada linha interna e depois sum() no resultado soma toda a matriz."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a energia total distribuída em todas as células de grade."]},
                {"titulo": "Exemplo neutro", "exemplo": "tabela = [[2, 3], [4, 5]]\nprint(sum(sum(l) for l in tabela))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some todos os números de grade e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma total da malha calculada! Energia atual: {energia}.",
            "dicas": ["Use sum(sum(linha) for linha in grade) dentro de print()."],
        },
    ],
}