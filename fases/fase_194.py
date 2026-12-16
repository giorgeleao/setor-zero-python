# -*- coding: utf-8 -*-
"""Fase 194 — Encontrar chave de menor e maior valor em dicionário com d.get."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "carga": {"Norte": 65, "Sul": 25, "Leste": 90},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Encontre a chave de menor valor com min(carga, key=carga.get) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "carga": {"Norte": 65, "Sul": 25, "Leste": 90},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Encontre a chave de maior valor com max(carga, key=carga.get) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 194,
    "titulo": "Extremos no Dicionário",
    "conceito_logica": "Localizar a chave de menor ou maior valor usando min/max com key=dic.get",
    "boas_vindas_aria": "Fase 194: passar key=carga.get ao min() ou max() devolve diretamente o nome da chave extrema.",
    "missoes": [
        {
            "titulo": "Descobrir a chave de menor valor em carga com key=carga.get",
            "objetivo": "Use print(min(carga, key=carga.get)) para exibir a região com menor carga.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Iterar sobre um dicionário percorre suas chaves; passar key=dic.get faz min() escolher a chave de menor valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Em carga = {\"Norte\": 65, \"Sul\": 25, \"Leste\": 90}, descubra qual região tem menor carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pts = {"A": 40, "B": 12, "C": 28}\nprint(min(pts, key=pts.get))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(carga, key=carga.get) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Chave de menor valor encontrada! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(carga, key=carga.get))."],
        },
        {
            "titulo": "Descobrir a chave de maior valor em carga com key=carga.get",
            "objetivo": "Use print(max(carga, key=carga.get)) para exibir a região com maior carga.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com key=dic.get, max() devolve a chave associada ao maior valor numérico do dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual região de carga possui o maior valor."]},
                {"titulo": "Exemplo neutro", "exemplo": 'pts = {"A": 40, "B": 12, "C": 28}\nprint(max(pts, key=pts.get))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(carga, key=carga.get) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Chave de maior valor encontrada! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(carga, key=carga.get))."],
        },
    ],
}
