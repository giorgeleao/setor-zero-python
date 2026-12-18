# -*- coding: utf-8 -*-
"""Fase 295 — Achatar listas aninhadas com compreensão em duas cláusulas for."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "grade": [[1, 2], [3, 4], [5]]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Achate grade com [x for linha in grade for x in linha] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "grade": [[1, 2], [3, 4], [5]]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some todos os elementos de grade com sum(x for linha in grade for x in linha) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 295,
    "titulo": "Grade Linear",
    "conceito_logica": "Achatar listas aninhadas em uma única sequência com for encadeado",
    "boas_vindas_aria": "Fase 295: [x for linha in grade for x in linha] reúne todas as linhas em uma lista contínua.",
    "missoes": [
        {
            "titulo": "Achatar grade em lista única com compreensão",
            "objetivo": "Use print([x for linha in grade for x in linha]) para exibir a lista achatada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Na compreensão, o primeiro for percorre cada linha e o segundo percorre cada elemento x da linha."]},
                {"titulo": "História e contexto", "paragrafos": ["Transforme grade = [[1, 2], [3, 4], [5]] em uma única lista."]},
                {"titulo": "Exemplo neutro", "exemplo": "m = [[2, 4], [6]]\nprint([v for l in m for v in l])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x for linha in grade for x in linha] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Grade achatada em lista única! Energia atual: {energia}.",
            "dicas": ["Escreva print([x for linha in grade for x in linha])."],
        },
        {
            "titulo": "Somar todos os elementos da grade achatada",
            "objetivo": "Use print(sum(x for linha in grade for x in linha)) para exibir a soma total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar a expressão encadeada para sum() soma todos os valores da grade."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma total de grade."]},
                {"titulo": "Exemplo neutro", "exemplo": "m = [[2, 4], [6]]\nprint(sum(v for l in m for v in l))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(x for linha in grade for x in linha) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma da grade calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(x for linha in grade for x in linha))."],
        },
    ],
}
