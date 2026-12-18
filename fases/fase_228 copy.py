# -*- coding: utf-8 -*-
"""Fase 228 — Combinar fatiamento de lista com soma de elementos."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pacotes": [10, 20, 30, 40, 50]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a soma dos três primeiros pacotes com sum(pacotes[:3]) e print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pacotes": [10, 20, 30, 40, 50]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a soma dos dois últimos pacotes com sum(pacotes[-2:]) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 228,
    "titulo": "Soma de Fatias",
    "conceito_logica": "Somar trechos iniciais e finais de listas usando fatiamento com sum()",
    "boas_vindas_aria": "Fase 228: fatiar com [:3] ou [-2:] seleciona exatamente a janela que você quer somar.",
    "missoes": [
        {
            "titulo": "Somar os 3 primeiros elementos de pacotes com sum(pacotes[:3])",
            "objetivo": "Use print(sum(pacotes[:3])) para exibir a soma dos três primeiros.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A fatia pacotes[:3] pega os elementos dos índices 0, 1 e 2; passar isso para sum() soma esse início."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma dos 3 primeiros itens de pacotes = [10, 20, 30, 40, 50]."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 10, 15, 20]\nprint(sum(xs[:2]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(pacotes[:3]) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma inicial calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(pacotes[:3]))."],
        },
        {
            "titulo": "Somar os 2 últimos elementos de pacotes com sum(pacotes[-2:])",
            "objetivo": "Use print(sum(pacotes[-2:])) para exibir a soma dos dois últimos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A fatia pacotes[-2:] seleciona os dois últimos itens da lista e sum() calcula o total deles."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma dos 2 últimos itens de pacotes."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 10, 15, 20]\nprint(sum(xs[-2:]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(pacotes[-2:]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma final calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(pacotes[-2:]))."],
        },
    ],
}
