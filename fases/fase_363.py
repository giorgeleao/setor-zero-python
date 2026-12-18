# -*- coding: utf-8 -*-
"""Fase 363 — Escalar valores de dicionário com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pesos": {"A": 2, "B": 5, "C": 3},
        "fator": 10,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {k: v * fator for k, v in pesos.items()} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "pesos": {"A": 2, "B": 5, "C": 3},
        "fator": 10,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(v * fator for v in pesos.values()) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 363,
    "titulo": "Escala de Pesos",
    "conceito_logica": "Multiplicar valores de dicionário por fator em dict comprehension",
    "boas_vindas_aria": "Fase 363: {k: v * fator for k, v in pesos.items()} escala todas as métricas de uma vez.",
    "missoes": [
        {
            "titulo": "Escalar pesos pelo fator (10) com dict comprehension",
            "objetivo": "Use print({k: v * fator for k, v in pesos.items()}) para exibir o mapa escalado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A dict comprehension {k: v * fator for k, v in pesos.items()} gera um novo mapa sem mutar pesos."]},
                {"titulo": "História e contexto", "paragrafos": ["Multiplique cada valor de pesos por fator = 10."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"x": 2, "y": 4}\nprint({k: v * 3 for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v * fator for k, v in pesos.items()} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa escalado exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v * fator for k, v in pesos.items()})."],
        },
        {
            "titulo": "Somar os valores escalados com sum()",
            "objetivo": "Use print(sum(v * fator for v in pesos.values())) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar sum() sobre v * fator calcula o total escalado sem criar dicionário intermediário."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todos os pesos após multiplicar por 10."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"x": 2, "y": 4}\nprint(sum(v * 3 for v in d.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(v * fator for v in pesos.values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total escalado calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(v * fator for v in pesos.values()))."],
        },
    ],
}
