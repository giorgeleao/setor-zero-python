# -*- coding: utf-8 -*-
"""Fase 337 — Ordenar registros por campo numérico crescente com key=lambda."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "latencias": [
            {"nodo": "N1", "ms": 42},
            {"nodo": "N2", "ms": 18},
            {"nodo": "N3", "ms": 65},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene com key=lambda r: r['ms'] e exiba [r['nodo'] for r in ord] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "latencias": [
            {"nodo": "N1", "ms": 42},
            {"nodo": "N2", "ms": 18},
            {"nodo": "N3", "ms": 65},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba min(latencias, key=lambda r: r['ms'])['nodo'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 337,
    "titulo": "Menor Latência",
    "conceito_logica": "Ordenar e selecionar registros pelo menor valor de campo com key=lambda",
    "boas_vindas_aria": "Fase 337: ordenar por 'ms' coloca os nodos mais rápidos na frente.",
    "missoes": [
        {
            "titulo": "Ordenar nodos da menor para a maior latência ('ms')",
            "objetivo": "Use ord = sorted(latencias, key=lambda r: r[\"ms\"]) e exiba print([r[\"nodo\"] for r in ord]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar com key=lambda r: r[\"ms\"] coloca primeiro os nodos com menor tempo de resposta."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene latencias por \"ms\" crescente e exiba os nomes dos nodos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"n": "A", "t": 30}, {"n": "B", "t": 12}]\nord = sorted(ls, key=lambda x: x["t"])\nprint([x["n"] for x in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene latencias por \"ms\" e imprima [r[\"nodo\"] for r in ord] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Nodos ordenados por latência! Energia atual: {energia}.",
            "dicas": ["Use ord = sorted(latencias, key=lambda r: r[\"ms\"]) e chame print([r[\"nodo\"] for r in ord])."],
        },
        {
            "titulo": "Exibir o nodo com menor latência usando min(..., key=...)",
            "objetivo": "Use print(min(latencias, key=lambda r: r[\"ms\"])[\"nodo\"]) para exibir o mais rápido.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função min(latencias, key=lambda r: r[\"ms\"])[\"nodo\"] identifica o nodo mais rápido diretamente."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre qual nodo tem o menor tempo em ms."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"n": "A", "t": 30}, {"n": "B", "t": 12}]\nprint(min(ls, key=lambda x: x["t"])["n"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(latencias, key=lambda r: r[\"ms\"])[\"nodo\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Nodo de menor latência exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(latencias, key=lambda r: r[\"ms\"])[\"nodo\"])."],
        },
    ],
}
