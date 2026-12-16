# -*- coding: utf-8 -*-
"""Fase 176 — Ordenar listas de tuplas por posição específica."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("N1", 70), ("N2", 30), ("N3", 50)],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene pares pelo segundo valor com sorted(pares, key=lambda x: x[1]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pares": [("N1", 70), ("N2", 30), ("N3", 50)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene pares pelo segundo valor em ordem decrescente (reverse=True) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 176,
    "titulo": "Ordenar Tuplas",
    "conceito_logica": "Ordenar sequências de tuplas por índice com sorted(..., key=lambda x: x[1])",
    "boas_vindas_aria": "Fase 176: key=lambda x: x[1] ordena tuplas pelo segundo elemento sem alterar o conteúdo interno.",
    "missoes": [
        {
            "titulo": "Ordenar pares do menor para o maior segundo valor",
            "objetivo": "Use print(sorted(pares, key=lambda x: x[1])) para exibir os pares ordenados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em uma lista de tuplas (codigo, valor), key=lambda x: x[1] ordena usando o índice 1."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene pares = [(\"N1\", 70), (\"N2\", 30), (\"N3\", 50)] pelo segundo valor crescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ts = [("A", 20), ("B", 5), ("C", 12)]\nprint(sorted(ts, key=lambda t: t[1]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(pares, key=lambda x: x[1]) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tuplas ordenadas pelo segundo elemento! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(pares, key=lambda x: x[1]))."],
        },
        {
            "titulo": "Ordenar pares do maior para o menor segundo valor",
            "objetivo": "Use print(sorted(pares, key=lambda x: x[1], reverse=True)) para ordenar decrescente.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Adicionar reverse=True coloca os maiores valores do índice 1 no início."]},
                {"titulo": "História e contexto", "paragrafos": ["Exiba pares ordenados do maior para o menor segundo valor."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ts = [("A", 20), ("B", 5), ("C", 12)]\nprint(sorted(ts, key=lambda t: t[1], reverse=True))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(pares, key=lambda x: x[1], reverse=True) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ordenação decrescente de tuplas concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(pares, key=lambda x: x[1], reverse=True))."],
        },
    ],
}
