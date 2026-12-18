# -*- coding: utf-8 -*-
"""Fase 153 — Filtrar pares chave-valor de dicionário com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cargas": {"Norte": 90, "Sul": 40, "Leste": 85},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre {k: v for k, v in cargas.items() if v >= 80} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cargas": {"Norte": 90, "Sul": 40, "Leste": 85},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba apenas as chaves de cargas com valor >= 80 usando list comprehension e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 153,
    "titulo": "Filtro de Dicionário",
    "conceito_logica": "Selecionar entradas de dicionário por condição com {k: v for k, v in d.items() if ...}",
    "boas_vindas_aria": "Fase 153: filtrar dicionários com .items() mantém apenas os registros que passam no critério.",
    "missoes": [
        {
            "titulo": "Manter apenas regiões de cargas com valor >= 80",
            "objetivo": "Use print({k: v for k, v in cargas.items() if v >= 80}) para exibir o dicionário filtrado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Adicionar if v >= 80 ao final de uma dict comprehension filtra os pares que entram no novo dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe de cargas = {\"Norte\": 90, \"Sul\": 40, \"Leste\": 85} apenas as regiões com carga >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'vals = {"a": 10, "b": 50, "c": 30}\nprint({k: v for k, v in vals.items() if v >= 30})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v for k, v in cargas.items() if v >= 80} com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Dicionário filtrado com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v for k, v in cargas.items() if v >= 80})."],
        },
        {
            "titulo": "Listar nomes das regiões com carga >= 80",
            "objetivo": "Use print([k for k, v in cargas.items() if v >= 80]) para exibir só os nomes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar apenas k na expressão inicial da comprehension gera uma lista com as chaves aprovadas."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste apenas os nomes das regiões com carga >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": 'vals = {"a": 10, "b": 50, "c": 30}\nprint([k for k, v in vals.items() if v >= 30])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [k for k, v in cargas.items() if v >= 80] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Nomes das regiões filtradas exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([k for k, v in cargas.items() if v >= 80])."],
        },
    ],
}
