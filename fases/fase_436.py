# -*- coding: utf-8 -*-
"""Fase 436 — Reverter sequências com fatiamento [::-1]."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "passos": ["P1", "P2", "P3", "P4"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba passos[::-1] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "passos": ["P1", "P2", "P3", "P4"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba passos[::-1][0] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 436,
    "titulo": "Desfazer Sequência",
    "conceito_logica": "Inverter listas com [::-1] para inspecionar ordem reversa",
    "boas_vindas_aria": "Fase 436: passos[::-1] mostra o histórico do último passo para o primeiro.",
    "missoes": [
        {
            "titulo": "Exibir passos em ordem reversa com passos[::-1]",
            "objetivo": "Use print(passos[::-1]) para exibir a lista invertida.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A fatia [::-1] percorre a lista de trás para frente sem alterar a original."]},
                {"titulo": "História e contexto", "paragrafos": ["Inverta passos = [\"P1\", \"P2\", \"P3\", \"P4\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "C"]\nprint(xs[::-1])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba passos[::-1] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Sequência invertida! Energia atual: {energia}.",
            "dicas": ["Escreva print(passos[::-1])."],
        },
        {
            "titulo": "Exibir o último passo original usando passos[::-1][0]",
            "objetivo": "Use print(passos[::-1][0]) para exibir o primeiro item da inversão.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Indexar [0] após [::-1] acessa o elemento mais recente da lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o último passo registrado em passos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B", "C"]\nprint(xs[::-1][0])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba passos[::-1][0] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Último passo exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(passos[::-1][0])."],
        },
    ],
}
