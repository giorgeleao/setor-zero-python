# -*- coding: utf-8 -*-
"""Fase 377 — Ordenar entradas de dicionário por valor com sorted(d.items(), key=...)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "carga": {"N1": 80, "N2": 30, "N3": 60},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene com sorted(carga.items(), key=lambda item: item[1]) e exiba [k for k, _ in ord] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "carga": {"N1": 80, "N2": 30, "N3": 60},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(carga.items(), key=lambda item: item[1])[0] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 377,
    "titulo": "Ranking por Valor",
    "conceito_logica": "Ordenar itens de dicionário pelo valor usando key=lambda item: item[1]",
    "boas_vindas_aria": "Fase 377: sorted(carga.items(), key=lambda item: item[1]) ordena chaves pela carga.",
    "missoes": [
        {
            "titulo": "Ordenar chaves de carga do menor para o maior valor",
            "objetivo": "Use ord = sorted(carga.items(), key=lambda item: item[1]) e exiba print([k for k, _ in ord]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em carga.items(), cada item é (chave, valor); usar item[1] ordena pelo valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene as chaves de carga pela carga crescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"B": 20, "A": 5}\nord = sorted(d.items(), key=lambda kv: kv[1])\nprint([k for k, _ in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene carga.items() por item[1] e imprima as chaves com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Chaves ordenadas por valor! Energia atual: {energia}.",
            "dicas": ["Use ord = sorted(carga.items(), key=lambda item: item[1]) e chame print([k for k, _ in ord])."],
        },
        {
            "titulo": "Exibir a chave com maior carga usando max(..., key=...)",
            "objetivo": "Use print(max(carga.items(), key=lambda item: item[1])[0]) para exibir a chave.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função max(carga.items(), key=lambda item: item[1])[0] devolve a chave de maior valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre qual chave tem a maior carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"B": 20, "A": 5}\nprint(max(d.items(), key=lambda kv: kv[1])[0])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(carga.items(), key=lambda item: item[1])[0] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Chave de maior carga exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(carga.items(), key=lambda item: item[1])[0])."],
        },
    ],
}
