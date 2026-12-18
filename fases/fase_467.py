# -*- coding: utf-8 -*-
"""Fase 467 — Ordenar registros por chave composta (prioridade, id)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [(2, "T2"), (1, "T3"), (1, "T1")],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(tarefas) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [(2, "T2"), (1, "T3"), (1, "T1")],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [t[1] for t in sorted(tarefas)] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 467,
    "titulo": "Fila de Desempate",
    "conceito_logica": "Ordenar tuplas lexicograficamente por prioridade e identificador",
    "boas_vindas_aria": "Fase 467: tuplas (prioridade, id) ordenam pela prioridade e desempatam pelo código.",
    "missoes": [
        {
            "titulo": "Ordenar tarefas por prioridade e desempate lexicográfico",
            "objetivo": "Use print(sorted(tarefas)) para exibir a fila ordenada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em Python, sorted() compara tuplas da esquerda para a direita automaticamente."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene tarefas = [(2, \"T2\"), (1, \"T3\"), (1, \"T1\")]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [(2, "B"), (1, "B"), (1, "A")]\nprint(sorted(xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(tarefas) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Fila ordenada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(tarefas))."],
        },
        {
            "titulo": "Exibir apenas a sequência de códigos na ordem da fila",
            "objetivo": "Use print([t[1] for t in sorted(tarefas)]) para exibir os códigos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Extrair t[1] após sorted(tarefas) gera a ordem final de execução."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os códigos das tarefas após a ordenação."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [(2, "B"), (1, "A")]\nprint([x[1] for x in sorted(xs)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [t[1] for t in sorted(tarefas)] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sequência de execução exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print([t[1] for t in sorted(tarefas)])."],
        },
    ],
}
