# -*- coding: utf-8 -*-
"""Fase 399 — Combinar listas paralelas em dicionário com dict(zip(...))."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "chaves": ["C1", "C2", "C3"],
        "valores": [15, 30, 45],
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
        "chaves": ["C1", "C2", "C3"],
        "valores": [15, 30, 45],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(dict(zip(chaves, valores)).values()) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 399,
    "titulo": "Montagem de Mapa",
    "conceito_logica": "Parear chaves e valores de listas paralelas com dict(zip())",
    "boas_vindas_aria": "Fase 399: dict(zip(chaves, valores)) alinha colunas paralelas em um dicionário.",
    "missoes": [
        {
            "titulo": "Construir dicionário a partir de chaves e valores com dict(zip())",
            "objetivo": "Use print(dict(zip(chaves, valores))) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função dict(zip(chaves, valores)) associa cada chave ao valor na mesma posição."]},
                {"titulo": "História e contexto", "paragrafos": ["Monte o mapa combinando chaves e valores."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["A", "B"]\nvs = [1, 2]\nprint(dict(zip(ks, vs)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba dict(zip(chaves, valores)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa montado com zip()! Energia atual: {energia}.",
            "dicas": ["Escreva print(dict(zip(chaves, valores)))."],
        },
        {
            "titulo": "Somar todos os valores do mapa construído",
            "objetivo": "Use print(sum(dict(zip(chaves, valores)).values())) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Acessar .values() sobre o dicionário montado permite somar os valores associados."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todos os valores do mapa resultante."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["A", "B"]\nvs = [1, 2]\nprint(sum(dict(zip(ks, vs)).values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(dict(zip(chaves, valores)).values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total do mapa calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(dict(zip(chaves, valores)).values()))."],
        },
    ],
}
