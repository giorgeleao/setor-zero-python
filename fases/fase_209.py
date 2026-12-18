# -*- coding: utf-8 -*-
"""Fase 209 — Escrever funções que agregam campos de listas de dicionários."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [
            {"id": "T1", "pts": 20},
            {"id": "T2", "pts": 35},
            {"id": "T3", "pts": 15},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que some 'pts' de uma lista de dicionários, chame com tarefas e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "tarefas": [
            {"id": "T1", "pts": 20},
            {"id": "T2", "pts": 35},
            {"id": "T3", "pts": 15},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que retorne o 'id' da tarefa com maior 'pts', chame com tarefas e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 209,
    "titulo": "Agregador em Função",
    "conceito_logica": "Encapsular soma e busca de máximo por chave em funções sobre listas de dicionários",
    "boas_vindas_aria": "Fase 209: encapsular a agregação de campos em funções deixa a leitura do código mais limpa.",
    "missoes": [
        {
            "titulo": "Somar 'pts' das tarefas por meio de função",
            "objetivo": "Defina total_pts(ts) retornando sum(t.get(\"pts\", 0) for t in ts), chame com tarefas e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Receber uma lista de dicionários em uma função permite somar um campo específico em um único ponto."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todos os valores de \"pts\" em tarefas por meio de uma função."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def soma_v(xs):\n    return sum(x.get("v", 0) for x in xs)\n\nprint(soma_v([{"v": 10}, {"v": 20}]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina total_pts(ts), chame com tarefas e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Total de 'pts' calculado por função! Energia atual: {energia}.",
            "dicas": ["Retorne sum(t.get(\"pts\", 0) for t in ts) e imprima total_pts(tarefas)."],
        },
        {
            "titulo": "Retornar 'id' da tarefa de maior 'pts' por meio de função",
            "objetivo": "Defina maior_tarefa(ts) retornando max(ts, key=lambda t: t.get(\"pts\", 0))[\"id\"], chame com tarefas e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar max(..., key=lambda t: t.get(\"pts\", 0))[\"id\"] dentro da função retorna direto o identificador do maior item."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra o \"id\" da tarefa com maior pontuação em tarefas usando uma função."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def top_cod(xs):\n    return max(xs, key=lambda x: x.get("v", 0))["cod"]\n\nprint(top_cod([{"cod": "A", "v": 5}, {"cod": "B", "v": 15}]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina maior_tarefa(ts), chame com tarefas e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tarefa de maior pontuação identificada por função! Energia atual: {energia}.",
            "dicas": ["Retorne max(ts, key=lambda t: t.get(\"pts\", 0))[\"id\"] e imprima maior_tarefa(tarefas)."],
        },
    ],
}
