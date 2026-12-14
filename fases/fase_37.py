# -*- coding: utf-8 -*-
"""Fase 37 — Ordenar listas em ordem crescente e decrescente com sorted()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "tempos": [42, 15, 88, 23]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene tempos com sorted(tempos) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "tempos": [42, 15, 88, 23]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene tempos do maior para o menor com sorted(tempos, reverse=True) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 37,
    "titulo": "Fila de Prioridade",
    "conceito_logica": "Ordenar listas com sorted() e reverse=True",
    "boas_vindas_aria": "Fase 37: sorted() devolve uma nova lista organizada sem perder a original.",
    "missoes": [
        {
            "titulo": "Ordenar em ordem crescente",
            "objetivo": "Use print(sorted(tempos)) para mostrar os tempos do menor para o maior.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função sorted(lista) retorna uma nova lista ordenada em ordem crescente."]},
                {"titulo": "História e contexto", "paragrafos": ["Os tempos de resposta registrados foram tempos = [42, 15, 88, 23]."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [9, 2, 7]\nprint(sorted(nums))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba tempos em ordem crescente usando sorted(tempos) e print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Tempos ordenados! Energia atual: {energia}.",
            "dicas": ["Use print(sorted(tempos))."],
        },
        {
            "titulo": "Ordenar em ordem decrescente",
            "objetivo": "Use print(sorted(tempos, reverse=True)) para exibir do maior para o menor.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar reverse=True dentro de sorted() inverte a ordenação para decrescente."]},
                {"titulo": "História e contexto", "paragrafos": ["Agora liste os maiores tempos primeiro para priorizar manutenção."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [9, 2, 7]\nprint(sorted(nums, reverse=True))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use sorted(tempos, reverse=True) e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Prioridade decrescente definida! Energia atual: {energia}.",
            "dicas": ["Lembre-se de escrever True com T maiúsculo."],
        },
    ],
}