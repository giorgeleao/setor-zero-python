# -*- coding: utf-8 -*-
"""Fase 148 — Agrupar itens em listas por categoria dentro de um dicionário."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": [
            ("Norte", 20),
            ("Sul", 30),
            ("Norte", 40),
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Agrupe os valores por categoria em um dicionário de listas (setdefault) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "itens": [
            ("Norte", 20),
            ("Sul", 30),
            ("Norte", 40),
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule e exiba a média ou soma dos valores agrupados de 'Norte' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 148,
    "titulo": "Agrupador em Listas",
    "conceito_logica": "Coletar múltiplos valores por chave em listas usando .setdefault(chave, []).append(val)",
    "boas_vindas_aria": "Fase 148: .setdefault(chave, []) cria uma lista na primeira vez que a chave aparece.",
    "missoes": [
        {
            "titulo": "Agrupar valores de itens por categoria em dicionário",
            "objetivo": "Use grupos = {} e para cada cat, val em itens: grupos.setdefault(cat, []).append(val); exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método dic.setdefault(chave, []).append(valor) garante uma lista para cada chave e adiciona o valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Agrupe os números por região a partir de itens = [(\"Norte\", 20), (\"Sul\", 30), (\"Norte\", 40)]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pares = [("A", 1), ("B", 2), ("A", 3)]\nd = {}\nfor k, v in pares:\n    d.setdefault(k, []).append(v)\nprint(d)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Agrupe itens por categoria em um dicionário e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Valores agrupados em listas! Energia atual: {energia}.",
            "dicas": ["Use grupos.setdefault(cat, []).append(val) dentro do laço for."],
        },
        {
            "titulo": "Somar valores agrupados de 'Norte'",
            "objetivo": "Agrupe os valores em grupos e exiba print(sum(grupos.get(\"Norte\", []))).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com os valores agrupados em lista, sum(grupos[\"Norte\"]) calcula o total daquela categoria."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a soma dos valores agrupados para \"Norte\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pares = [("A", 1), ("A", 3)]\nd = {}\nfor k, v in pares:\n    d.setdefault(k, []).append(v)\nprint(sum(d["A"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Agrupe os itens e imprima a soma de \"Norte\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma da categoria 'Norte' exibida! Energia atual: {energia}.",
            "dicas": ["Após preencher grupos, chame print(sum(grupos[\"Norte\"]))."],
        },
    ],
}