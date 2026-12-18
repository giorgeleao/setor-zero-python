# -*- coding: utf-8 -*-
"""Fase 447 — Construir dicionário a partir de listas paralelas com dict(zip())."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "chaves": ["N1", "N2", "N3"],
        "valores": [100, 80, 60],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba dict(zip(chaves, valores)) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "chaves": ["N1", "N2", "N3"],
        "valores": [100, 80, 60],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(dict(zip(chaves, valores)).values()) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 447,
    "titulo": "Montagem de Mapa",
    "conceito_logica": "Parear listas paralelas em dicionário usando dict(zip())",
    "boas_vindas_aria": "Fase 447: dict(zip(chaves, valores)) associa cada nodo ao seu valor em uma linha.",
    "missoes": [
        {
            "titulo": "Combinar chaves e valores em dicionário com dict(zip())",
            "objetivo": "Use print(dict(zip(chaves, valores))) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar zip(chaves, valores) para dict() cria pares chave-valor de forma direta."]},
                {"titulo": "História e contexto", "paragrafos": ["Monte o dicionário associando chaves a valores."]},
                {"titulo": "Exemplo neutro", "exemplo": 'k = ["A", "B"]\nv = [1, 2]\nprint(dict(zip(k, v)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba dict(zip(chaves, valores)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Dicionário montado! Energia atual: {energia}.",
            "dicas": ["Escreva print(dict(zip(chaves, valores)))."],
        },
        {
            "titulo": "Somar os valores do dicionário montado",
            "objetivo": "Use print(sum(dict(zip(chaves, valores)).values())) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Acessar .values() no dicionário resultante permite agregar os valores."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todos os valores associados em dict(zip(chaves, valores))."]},
                {"titulo": "Exemplo neutro", "exemplo": 'k = ["A", "B"]\nv = [1, 2]\nprint(sum(dict(zip(k, v)).values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(dict(zip(chaves, valores)).values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma do mapa calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(dict(zip(chaves, valores)).values()))."],
        },
    ],
}
