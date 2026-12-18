# -*- coding: utf-8 -*-
"""Fase 473 — Normalizar chaves de dicionário para maiúsculas com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "metricas": {"cpu": 70, "ram": 80, "io": 65},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {k.upper(): v for k, v in metricas.items()} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "metricas": {"cpu": 70, "ram": 80, "io": 65},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(k.upper() for k in metricas) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 473,
    "titulo": "Chaves em Caixa Alta",
    "conceito_logica": "Padronizar chaves com .upper() em dict comprehension",
    "boas_vindas_aria": "Fase 473: {k.upper(): v for k, v in metricas.items()} unifica os nomes do painel.",
    "missoes": [
        {
            "titulo": "Converter todas as chaves de metricas para maiúsculas",
            "objetivo": "Use print({k.upper(): v for k, v in metricas.items()}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dict comprehension permite transformar a chave com k.upper() mantendo o valor v."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize as chaves de metricas em caixa alta."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 1, "b": 2}\nprint({k.upper(): v for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k.upper(): v for k, v in metricas.items()} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Chaves padronizadas! Energia atual: {energia}.",
            "dicas": ["Escreva print({k.upper(): v for k, v in metricas.items()})."],
        },
        {
            "titulo": "Listar as chaves em maiúsculas em ordem alfabética",
            "objetivo": "Use print(sorted(k.upper() for k in metricas)) para exibir a lista.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar sorted() com k.upper() entrega o índice de métricas em ordem."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre as chaves de metricas em maiúsculas e ordenadas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"b": 2, "a": 1}\nprint(sorted(k.upper() for k in d))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(k.upper() for k in metricas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Índice ordenado exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(k.upper() for k in metricas))."],
        },
    ],
}
