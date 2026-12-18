# -*- coding: utf-8 -*-
"""Fase 367 — Ordenar tarefas por prioridade e desempate alfabético."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [
            {"nome": "LOG", "prio": 2},
            {"nome": "SYNC", "prio": 1},
            {"nome": "AUDIT", "prio": 1},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene com key=lambda t: (t['prio'], t['nome']) e exiba [t['nome'] for t in ord] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [
            {"nome": "LOG", "prio": 2},
            {"nome": "SYNC", "prio": 1},
            {"nome": "AUDIT", "prio": 1},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba min(tarefas, key=lambda t: (t['prio'], t['nome']))['nome'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 367,
    "titulo": "Fila Prioritária",
    "conceito_logica": "Ordenar registros por chave composta (prioridade, nome) com sorted()",
    "boas_vindas_aria": "Fase 367: tuplas em key= ordenam por prioridade e desempatam por nome.",
    "missoes": [
        {
            "titulo": "Ordenar tarefas por (prio, nome) e listar nomes",
            "objetivo": "Use ord = sorted(tarefas, key=lambda t: (t[\"prio\"], t[\"nome\"])) e exiba print([t[\"nome\"] for t in ord]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar (t[\"prio\"], t[\"nome\"]) em key= aplica desempate automático por nome quando a prioridade empata."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene tarefas por prioridade e desempate por nome."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"n": "B", "p": 1}, {"n": "A", "p": 1}]\nord = sorted(ls, key=lambda x: (x["p"], x["n"]))\nprint([x["n"] for x in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene tarefas por (t[\"prio\"], t[\"nome\"]) e imprima os nomes com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Fila ordenada por prioridade e nome! Energia atual: {energia}.",
            "dicas": ["Use ord = sorted(tarefas, key=lambda t: (t[\"prio\"], t[\"nome\"])) e chame print([t[\"nome\"] for t in ord])."],
        },
        {
            "titulo": "Exibir a próxima tarefa da fila com min(..., key=...)",
            "objetivo": "Use print(min(tarefas, key=lambda t: (t[\"prio\"], t[\"nome\"]))[\"nome\"]) para exibir a tarefa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar min() com a chave composta (prio, nome) seleciona a primeira tarefa a executar."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre qual tarefa vem primeiro na fila."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"n": "B", "p": 1}, {"n": "A", "p": 1}]\nprint(min(ls, key=lambda x: (x["p"], x["n"]))["n"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba min(tarefas, key=lambda t: (t[\"prio\"], t[\"nome\"]))[\"nome\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Próxima tarefa identificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(min(tarefas, key=lambda t: (t[\"prio\"], t[\"nome\"]))[\"nome\"])."],
        },
    ],
}
