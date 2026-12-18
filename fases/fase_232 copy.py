# -*- coding: utf-8 -*-
"""Fase 232 — Encontrar menor e maior item em lista de tuplas com key."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("P1", 30), ("P2", 12), ("P3", 45)],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use min(pares, key=lambda p: p[1]) e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("P1", 30), ("P2", 12), ("P3", 45)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use max(pares, key=lambda p: p[1])[0] e exiba o rótulo do maior com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 232,
    "titulo": "Extremos em Tuplas",
    "conceito_logica": "Selecionar mínimo e máximo por posição de tupla usando key=lambda",
    "boas_vindas_aria": "Fase 232: informar key=lambda p: p[1] faz min() e max() compararem o segundo elemento da tupla.",
    "missoes": [
        {
            "titulo": "Encontrar tupla de menor valor com min(pares, key=lambda p: p[1])",
            "objetivo": "Use print(min(pares, key=lambda p: p[1])) para exibir a tupla mínima.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com key=lambda p: p[1], min() avalia cada tupla pelo seu segundo elemento (índice 1)."]},
                {"titulo": "História e contexto", "paragrafos": ["Encontre em pares = [(\"P1\", 30), (\"P2\", 12), (\"P3\", 45)] a tupla com menor valor."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ts = [("A", 9), ("B", 4)]\nprint(min(ts, key=lambda t: t[1]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(pares, key=lambda p: p[1]) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tupla de menor valor encontrada! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(pares, key=lambda p: p[1]))."],
        },
        {
            "titulo": "Exibir rótulo [0] da tupla de maior valor com max()",
            "objetivo": "Use print(max(pares, key=lambda p: p[1])[0]) para exibir o rótulo do máximo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Indexar [0] após max(pares, key=lambda p: p[1]) extrai o rótulo da tupla vencedora."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o rótulo (posição 0) da tupla com maior valor em pares."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ts = [("A", 9), ("B", 4)]\nprint(max(ts, key=lambda t: t[1])[0])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(pares, key=lambda p: p[1])[0] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Rótulo de maior valor exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(pares, key=lambda p: p[1])[0])."],
        },
    ],
}
