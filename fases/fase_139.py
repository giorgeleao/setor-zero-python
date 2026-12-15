# -*- coding: utf-8 -*-
"""Fase 139 — Ordenar chaves de dicionário pelos seus valores com sorted(..., key=d.get)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "niveis": {"Norte": 60, "Sul": 95, "Leste": 40},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene as chaves de niveis pelo valor com sorted(niveis, key=niveis.get) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "niveis": {"Norte": 60, "Sul": 95, "Leste": 40},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene as chaves de niveis do maior para o menor valor (reverse=True) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 139,
    "titulo": "Ranking de Chaves",
    "conceito_logica": "Ordenar chaves de dicionário pelo valor associado com sorted(d, key=d.get)",
    "boas_vindas_aria": "Fase 139: sorted(dic, key=dic.get) devolve as chaves na ordem dos seus valores.",
    "missoes": [
        {
            "titulo": "Ordenar regiões de niveis do menor para o maior valor",
            "objetivo": "Use print(sorted(niveis, key=niveis.get)) para exibir as chaves ordenadas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar key=dicionario.get ao sorted(dicionario) ordena as chaves de acordo com o valor de cada uma."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene as regiões de niveis = {\"Norte\": 60, \"Sul\": 95, \"Leste\": 40} da menor para a maior carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pts = {"A": 30, "B": 10, "C": 20}\nprint(sorted(pts, key=pts.get))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(niveis, key=niveis.get) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Chaves ordenadas por valor! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(niveis, key=niveis.get))."],
        },
        {
            "titulo": "Ordenar regiões de niveis do maior para o menor valor",
            "objetivo": "Use print(sorted(niveis, key=niveis.get, reverse=True)) para ordenar em ordem decrescente.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar key=dicionario.get com reverse=True coloca as chaves de maior valor primeiro."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre as regiões de niveis da maior para a menor carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pts = {"A": 30, "B": 10, "C": 20}\nprint(sorted(pts, key=pts.get, reverse=True))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(niveis, key=niveis.get, reverse=True) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ranking decrescente de chaves exibido! Energia atual: {energia}.",
            "dicas": ["Adicione reverse=True dentro de sorted(niveis, key=niveis.get, reverse=True)."],
        },
    ],
}