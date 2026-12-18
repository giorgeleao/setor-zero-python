# -*- coding: utf-8 -*-
"""Fase 212 — Agrupar valores por chave em listas dentro de um dicionário."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": [
            ("Norte", 10),
            ("Sul", 20),
            ("Norte", 30),
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Agrupe os valores em um dicionário de listas (grupos.setdefault(k, []).append(v)) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "eventos": [
            ("Norte", 10),
            ("Sul", 20),
            ("Norte", 30),
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Agrupe em grupos e exiba a soma da lista de 'Norte' com sum(grupos['Norte']) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 212,
    "titulo": "Agrupador em Lista",
    "conceito_logica": "Agrupar ocorrências por chave em listas usando setdefault()",
    "boas_vindas_aria": "Fase 212: setdefault(chave, []) garante uma lista pronta para receber novos valores sem erro de chave.",
    "missoes": [
        {
            "titulo": "Agrupar eventos por chave em dicionário de listas com setdefault()",
            "objetivo": "Use grupos = {} e no for k, v in eventos: faça grupos.setdefault(k, []).append(v); exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método setdefault(k, []) devolve a lista de k (criando [] se k ainda não existir) para permitir .append(v)."]},
                {"titulo": "História e contexto", "paragrafos": ["Agrupe os valores de eventos = [(\"Norte\", 10), (\"Sul\", 20), (\"Norte\", 30)] por região."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pares = [("A", 1), ("B", 2), ("A", 3)]\nd = {}\nfor k, v in pares:\n    d.setdefault(k, []).append(v)\nprint(d)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Agrupe os itens de eventos em grupos e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Eventos agrupados em listas por chave! Energia atual: {energia}.",
            "dicas": ["Use grupos.setdefault(k, []).append(v) dentro do laço for."],
        },
        {
            "titulo": "Somar valores agrupados na chave 'Norte'",
            "objetivo": "Agrupe em grupos e exiba print(sum(grupos[\"Norte\"])).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Como grupos[\"Norte\"] é uma lista de números, você pode passar essa lista direto para sum()."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma dos valores agrupados em \"Norte\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pares = [("A", 1), ("A", 3)]\nd = {}\nfor k, v in pares:\n    d.setdefault(k, []).append(v)\nprint(sum(d["A"]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Agrupe em grupos e imprima sum(grupos[\"Norte\"]) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma do grupo 'Norte' calculada! Energia atual: {energia}.",
            "dicas": ["Após montar grupos, chame print(sum(grupos[\"Norte\"]))."],
        },
    ],
}
