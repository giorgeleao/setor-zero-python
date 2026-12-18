# -*- coding: utf-8 -*-
"""Fase 427 — Selecionar extremos de pares (codigo, carga) com key."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodos": [("N1", 40), ("N2", 95), ("N3", 15)],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(nodos, key=lambda n: n[1])[0] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "nodos": [("N1", 40), ("N2", 95), ("N3", 15)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba min(nodos, key=lambda n: n[1])[0] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 427,
    "titulo": "Extremos de Carga",
    "conceito_logica": "Localizar o maior e o menor par por campo usando key=lambda",
    "boas_vindas_aria": "Fase 427: max() e min() com key=lambda n: n[1] acham os extremos em uma passada.",
    "missoes": [
        {
            "titulo": "Exibir o código do nodo com maior carga",
            "objetivo": "Use print(max(nodos, key=lambda n: n[1])[0]) para exibir o código.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar key=lambda n: n[1] compara pares pela carga e [0] extrai o código."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual nodo de nodos tem a maior carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ps = [("A", 10), ("B", 50)]\nprint(max(ps, key=lambda x: x[1])[0])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(nodos, key=lambda n: n[1])[0] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Nodo de pico identificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(nodos, key=lambda n: n[1])[0])."],
        },
        {
            "titulo": "Exibir o código do nodo com menor carga",
            "objetivo": "Use print(min(nodos, key=lambda n: n[1])[0]) para exibir o código.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função min() com a mesma chave localiza o nodo menos carregado."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual nodo de nodos tem a menor carga."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ps = [("A", 10), ("B", 50)]\nprint(min(ps, key=lambda x: x[1])[0])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(nodos, key=lambda n: n[1])[0] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Nodo de menor carga identificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(nodos, key=lambda n: n[1])[0])."],
        },
    ],
}
