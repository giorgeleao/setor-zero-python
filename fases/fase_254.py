# -*- coding: utf-8 -*-
"""Fase 254 — Reverter sequências com [::-1] e list(reversed())."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "fila": ["A", "B", "C", "D"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba fila[::-1] com print() para inverter a ordem da fila."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "fila": ["A", "B", "C", "D"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba list(reversed(fila)) com print() para confirmar a reversão."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 254,
    "titulo": "Ordem Invertida",
    "conceito_logica": "Inverter listas sem mutação usando fatiamento [::-1] e reversed()",
    "boas_vindas_aria": "Fase 254: [::-1] e reversed() devolvem a sequência de trás para frente sem alterar fila.",
    "missoes": [
        {
            "titulo": "Inverter fila com fatiamento fila[::-1]",
            "objetivo": "Use print(fila[::-1]) para exibir a fila invertida.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O passo -1 em fila[::-1] percorre a lista do último elemento até o primeiro."]},
                {"titulo": "História e contexto", "paragrafos": ["Exiba fila = [\"A\", \"B\", \"C\", \"D\"] em ordem inversa."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [1, 2, 3]\nprint(xs[::-1])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba fila[::-1] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Fila invertida com [::-1]! Energia atual: {energia}.",
            "dicas": ["Escreva print(fila[::-1])."],
        },
        {
            "titulo": "Reverter fila com list(reversed(fila))",
            "objetivo": "Use print(list(reversed(fila))) para exibir a fila invertida.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função embutida reversed() cria um iterador reverso; list() materializa a lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme a reversão de fila usando reversed()."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [1, 2, 3]\nprint(list(reversed(xs)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(reversed(fila)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Fila revertida com reversed()! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(reversed(fila)))."],
        },
    ],
}
