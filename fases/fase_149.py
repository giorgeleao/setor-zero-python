# -*- coding: utf-8 -*-
"""Fase 149 — Processar itens em ordem de chegada (FIFO) com .pop(0)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "fila": ["REQ-1", "REQ-2", "REQ-3"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Remova e exiba o primeiro item da fila com fila.pop(0) usando print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "fila": ["REQ-1", "REQ-2", "REQ-3"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Após chamar fila.pop(0), exiba o que restou na fila com print(fila)."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 149,
    "titulo": "Fila de Atendimento",
    "conceito_logica": "Processar elementos na ordem FIFO (primeiro que entra, primeiro que sai)",
    "boas_vindas_aria": "Fase 149: fila.pop(0) retira o primeiro item da frente para processamento imediato.",
    "missoes": [
        {
            "titulo": "Retirar e exibir o primeiro pedido de fila com .pop(0)",
            "objetivo": "Use print(fila.pop(0)) para atender o primeiro item da fila.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar lista.pop(0) remove e retorna o elemento no índice 0 (o primeiro da fila)."]},
                {"titulo": "História e contexto", "paragrafos": ["A fila de requisições tem [\"REQ-1\", \"REQ-2\", \"REQ-3\"]. Atenda o primeiro."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tarefas = ["T1", "T2"]\nprint(tarefas.pop(0))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba fila.pop(0) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Primeiro item da fila atendido! Energia atual: {energia}.",
            "dicas": ["Escreva print(fila.pop(0))."],
        },
        {
            "titulo": "Exibir fila restante após remover o primeiro item",
            "objetivo": "Faça fila.pop(0) e exiba print(fila) com os itens restantes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Como .pop(0) altera a lista no lugar, exibir fila em seguida mostra quem permanece aguardando."]},
                {"titulo": "História e contexto", "paragrafos": ["Remova o primeiro item de fila e mostre a fila restante."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tarefas = ["T1", "T2", "T3"]\ntarefas.pop(0)\nprint(tarefas)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Chame fila.pop(0) e depois imprima fila com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Fila restante exibida! Energia atual: {energia}.",
            "dicas": ["Escreva fila.pop(0) em uma linha e print(fila) na seguinte."],
        },
    ],
}