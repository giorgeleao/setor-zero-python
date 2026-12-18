# -*- coding: utf-8 -*-
"""Fase 417 — Ordenar tarefas por prioridade e tempo estimado."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [
            {"id": "T1", "prio": 2, "min": 15},
            {"id": "T2", "prio": 1, "min": 30},
            {"id": "T3", "prio": 1, "min": 10},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene com key=lambda t: (t['prio'], t['min']) e exiba [t['id'] for t in ord] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [
            {"id": "T1", "prio": 2, "min": 15},
            {"id": "T2", "prio": 1, "min": 30},
            {"id": "T3", "prio": 1, "min": 10},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(t['min'] for t in tarefas) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 417,
    "titulo": "Fila Prioritária",
    "conceito_logica": "Ordenar por chave composta (prio, min) e somar duração total",
    "boas_vindas_aria": "Fase 417: (t['prio'], t['min']) executa primeiro as tarefas urgentes e mais curtas.",
    "missoes": [
        {
            "titulo": "Ordenar tarefas por (prio, min) e exibir os IDs",
            "objetivo": "Use ord = sorted(tarefas, key=lambda t: (t[\"prio\"], t[\"min\"])) e exiba print([t[\"id\"] for t in ord]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Tuplas na chave de sorted() aplicam critérios em cascata: primeiro prio, depois min."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene tarefas por prioridade e menor duração."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"id": "A", "p": 2, "m": 5}, {"id": "B", "p": 1, "m": 9}]\nord = sorted(ls, key=lambda x: (x["p"], x["m"]))\nprint([x["id"] for x in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene por (t[\"prio\"], t[\"min\"]) e imprima os IDs com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Fila priorizada! Energia atual: {energia}.",
            "dicas": ["Use ord = sorted(tarefas, key=lambda t: (t[\"prio\"], t[\"min\"])) e chame print([t[\"id\"] for t in ord])."],
        },
        {
            "titulo": "Somar o tempo total (min) de todas as tarefas",
            "objetivo": "Use print(sum(t[\"min\"] for t in tarefas)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar t[\"min\"] em uma expressão geradora estima a janela total da fila."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de 'min' em tarefas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"m": 5}, {"m": 9}]\nprint(sum(x["m"] for x in ls))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(t[\"min\"] for t in tarefas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tempo total da fila calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(t[\"min\"] for t in tarefas))."],
        },
    ],
}
