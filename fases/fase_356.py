# -*- coding: utf-8 -*-
"""Fase 356 — Percorrer sequências na ordem inversa com list(reversed(...))."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "fila": ["F1", "F2", "F3", "F4"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba list(reversed(fila)) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "fila": ["F1", "F2", "F3", "F4"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba list(reversed(fila))[0] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 356,
    "titulo": "Fila Invertida",
    "conceito_logica": "Inverter visualização de lista com reversed() preservando o original",
    "boas_vindas_aria": "Fase 356: list(reversed(fila)) gera uma visão invertida sem mutar fila.",
    "missoes": [
        {
            "titulo": "Exibir fila invertida com list(reversed(fila))",
            "objetivo": "Use print(list(reversed(fila))) para exibir a ordem reversa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função reversed() cria um iterador reverso; list() materializa a nova lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Inverta a visualização de fila = [\"F1\", \"F2\", \"F3\", \"F4\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "C"]\nprint(list(reversed(xs)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(reversed(fila)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Fila invertida exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(reversed(fila)))."],
        },
        {
            "titulo": "Consultar o primeiro elemento da fila invertida",
            "objetivo": "Use print(list(reversed(fila))[0]) para exibir o último item original.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Indexar [0] em list(reversed(fila)) acessa rapidamente o último elemento original."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quem assume a frente após inverter a fila."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "C"]\nprint(list(reversed(xs))[0])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(reversed(fila))[0] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Primeiro item invertido consultado! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(reversed(fila))[0])."],
        },
    ],
}
