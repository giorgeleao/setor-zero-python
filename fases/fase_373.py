# -*- coding: utf-8 -*-
"""Fase 373 — Filtrar pares de dicionário por condição com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "scores": {"A": 90, "B": 40, "C": 85},
        "corte": 80,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {k: v for k, v in scores.items() if v >= corte} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "scores": {"A": 90, "B": 40, "C": 85},
        "corte": 80,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len({k: v for k, v in scores.items() if v >= corte}) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 373,
    "titulo": "Mapa Aprovado",
    "conceito_logica": "Filtrar chaves e valores de dicionário em dict comprehension",
    "boas_vindas_aria": "Fase 373: {k: v for k, v in scores.items() if v >= corte} mantém apenas os aprovados.",
    "missoes": [
        {
            "titulo": "Filtrar scores com v >= corte (80) em novo dicionário",
            "objetivo": "Use print({k: v for k, v in scores.items() if v >= corte}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A cláusula if v >= corte dentro da dict comprehension descarta as chaves abaixo do corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Mantenha apenas as entradas de scores com v >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"X": 50, "Y": 10}\nprint({k: v for k, v in d.items() if v >= 30})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v for k, v in scores.items() if v >= corte} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa aprovado exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v for k, v in scores.items() if v >= corte})."],
        },
        {
            "titulo": "Contar quantos registros ficaram no mapa aprovado",
            "objetivo": "Use print(len({k: v for k, v in scores.items() if v >= corte})) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre o dicionário filtrado informa quantos itens passaram no corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos registros têm score >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"X": 50, "Y": 10}\nprint(len({k: v for k, v in d.items() if v >= 30}))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len({k: v for k, v in scores.items() if v >= corte}) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de aprovados exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len({k: v for k, v in scores.items() if v >= corte}))."],
        },
    ],
}
