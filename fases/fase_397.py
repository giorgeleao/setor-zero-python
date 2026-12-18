# -*- coding: utf-8 -*-
"""Fase 397 — Classificar registros por pontuação decrescente."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"cod": "U1", "pts": 60},
            {"cod": "U2", "pts": 95},
            {"cod": "U3", "pts": 78},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene com sorted(unidades, key=lambda u: u['pts'], reverse=True) e exiba [u['cod'] for u in ord] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "unidades": [
            {"cod": "U1", "pts": 60},
            {"cod": "U2", "pts": 95},
            {"cod": "U3", "pts": 78},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(unidades, key=lambda u: u['pts'])['pts'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 397,
    "titulo": "Ranking de Unidades",
    "conceito_logica": "Ordenar dicionários por campo numérico decrescente e extrair pico",
    "boas_vindas_aria": "Fase 397: reverse=True coloca a unidade de maior pontuação no topo.",
    "missoes": [
        {
            "titulo": "Ordenar códigos de unidades por 'pts' decrescente",
            "objetivo": "Use ord = sorted(unidades, key=lambda u: u[\"pts\"], reverse=True) e exiba print([u[\"cod\"] for u in ord]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar key=lambda u: u[\"pts\"] com reverse=True ordena do maior para o menor score."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene as unidades por pontuação decrescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"c": "A", "p": 10}, {"c": "B", "p": 30}]\nord = sorted(ls, key=lambda x: x["p"], reverse=True)\nprint([x["c"] for x in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene unidades por \"pts\" decrescente e imprima os códigos com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ranking das unidades exibido! Energia atual: {energia}.",
            "dicas": ["Use ord = sorted(unidades, key=lambda u: u[\"pts\"], reverse=True) e chame print([u[\"cod\"] for u in ord])."],
        },
        {
            "titulo": "Exibir a maior pontuação registrada em unidades",
            "objetivo": "Use print(max(unidades, key=lambda u: u[\"pts\"])[\"pts\"]) para exibir o pico.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função max(..., key=lambda u: u[\"pts\"])[\"pts\"] devolve o maior valor numérico."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o maior valor de 'pts' entre as unidades."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"c": "A", "p": 10}, {"c": "B", "p": 30}]\nprint(max(ls, key=lambda x: x["p"])["p"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(unidades, key=lambda u: u[\"pts\"])[\"pts\"] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Maior pontuação exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(unidades, key=lambda u: u[\"pts\"])[\"pts\"])."],
        },
    ],
}
