# -*- coding: utf-8 -*-
"""Fase 86 — Encontrar o dicionário de maior ou menor valor usando max/min com key."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "geradores": [
            {"nome": "G-A", "potencia": 65},
            {"nome": "G-B", "potencia": 120},
            {"nome": "G-C", "potencia": 90},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use max(geradores, key=lambda g: g['potencia']) e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "geradores": [
            {"nome": "G-A", "potencia": 65},
            {"nome": "G-B", "potencia": 120},
            {"nome": "G-C", "potencia": 90},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use min(geradores, key=lambda g: g['potencia']) e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 86,
    "titulo": "Pico e Vale com Chave",
    "conceito_logica": "Usar max() e min() com key=lambda em listas de dicionários",
    "boas_vindas_aria": "Fase 86: max() e min() também aceitam key=lambda para escolher o dicionário certo.",
    "missoes": [
        {
            "titulo": "Achar gerador de maior potência com max()",
            "objetivo": "Use max(geradores, key=lambda g: g[\"potencia\"]) e exiba o nome ou dicionário com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar key=lambda g: g[\"potencia\"] dentro de max() faz o Python comparar os dicionários pelo campo \"potencia\"."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista geradores reúne \"G-A\", \"G-B\" e \"G-C\" com suas potências."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"n": "X", "v": 10}, {"n": "Y", "v": 30}]\ntopo = max(itens, key=lambda i: i["v"])\nprint(topo["n"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Encontre o gerador de maior \"potencia\" usando max(..., key=lambda ...) e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Gerador de maior potência encontrado! Energia atual: {energia}.",
            "dicas": ["Use key=lambda g: g[\"potencia\"] dentro de max(geradores, ...)."],
        },
        {
            "titulo": "Achar gerador de menor potência com min()",
            "objetivo": "Use min(geradores, key=lambda g: g[\"potencia\"]) e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Assim como max(), a função min() aceita key=lambda para localizar o menor valor de um campo."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual gerador em geradores tem a menor \"potencia\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"n": "X", "v": 10}, {"n": "Y", "v": 30}]\nbase = min(itens, key=lambda i: i["v"])\nprint(base["n"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use min(geradores, key=lambda g: g[\"potencia\"]) e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Gerador de menor potência identificado! Energia atual: {energia}.",
            "dicas": ["Troque max por min mantendo key=lambda g: g[\"potencia\"]."],
        },
    ],
}