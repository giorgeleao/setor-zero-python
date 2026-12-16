# -*- coding: utf-8 -*-
"""Fase 166 — Remover itens duplicados mantendo a ordem original."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "canais": ["C1", "C2", "C1", "C3", "C2"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Remova duplicatas mantendo a ordem com list(dict.fromkeys(canais)) (ou laço) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "canais": ["C1", "C2", "C1", "C3", "C2"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba quantos canais únicos existem após remover duplicatas com len(...) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 166,
    "titulo": "Únicos em Ordem",
    "conceito_logica": "Eliminar duplicatas preservando a primeira aparição com dict.fromkeys()",
    "boas_vindas_aria": "Fase 166: dict.fromkeys() remove repetidos mantendo a ordem em que apareceram.",
    "missoes": [
        {
            "titulo": "Remover duplicatas de canais mantendo a ordem",
            "objetivo": "Use print(list(dict.fromkeys(canais))) para exibir os canais sem repetição.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Como dicionários em Python preservam a ordem de inserção, list(dict.fromkeys(lista)) remove duplicatas na ordem original."]},
                {"titulo": "História e contexto", "paragrafos": ["Limpe as repetições de canais = [\"C1\", \"C2\", \"C1\", \"C3\", \"C2\"] mantendo a ordem."]},
                {"titulo": "Exemplo neutro", "exemplo": 'seq = ["x", "y", "x", "z"]\nprint(list(dict.fromkeys(seq)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(dict.fromkeys(canais)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Duplicatas removidas com ordem preservada! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(dict.fromkeys(canais)))."],
        },
        {
            "titulo": "Contar canais únicos da lista canais",
            "objetivo": "Use print(len(dict.fromkeys(canais))) para exibir a quantidade de canais distintos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre dict.fromkeys(canais) conta quantas chaves distintas existem."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos canais únicos aparecem em canais."]},
                {"titulo": "Exemplo neutro", "exemplo": 'seq = ["x", "y", "x"]\nprint(len(dict.fromkeys(seq)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(dict.fromkeys(canais)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de canais únicos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(dict.fromkeys(canais)))."],
        },
    ],
}
