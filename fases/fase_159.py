# -*- coding: utf-8 -*-
"""Fase 159 — Combinar três listas em paralelo com zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ids": ["L1", "L2"],
        "cargas": [50, 80],
        "status": ["OK", "ALTO"],
    }


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Use for i, c, st in zip(ids, cargas, status): e exiba os três valores com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ids": ["L1", "L2"],
        "cargas": [50, 80],
        "status": ["OK", "ALTO"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte uma lista de tuplas ou dicionários com zip(ids, cargas, status) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 159,
    "titulo": "Trinca Sincronizada",
    "conceito_logica": "Iterar e agrupar três sequências paralelas com zip(a, b, c)",
    "boas_vindas_aria": "Fase 159: zip() aceita três ou mais listas e alinha cada posição lado a lado.",
    "missoes": [
        {
            "titulo": "Percorrer ids, cargas e status em paralelo com zip()",
            "objetivo": "Use for i, c, st in zip(ids, cargas, status): e imprima i, c, st com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar três listas a zip(l1, l2, l3) entrega uma tupla com os elementos da mesma posição em cada uma."]},
                {"titulo": "História e contexto", "paragrafos": ["Alinhe ids = [\"L1\", \"L2\"], cargas = [50, 80] e status = [\"OK\", \"ALTO\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = [1, 2]\nb = ["x", "y"]\nc = [True, False]\nfor n, ch, ok in zip(a, b, c):\n    print(n, ch, ok)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use zip(ids, cargas, status) no for e exiba os três valores com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Trinca sincronizada exibida! Energia atual: {energia}.",
            "dicas": ["Use for i, c, st in zip(ids, cargas, status): e chame print(i, c, st)."],
        },
        {
            "titulo": "Gerar lista de tuplas com list(zip(ids, cargas, status))",
            "objetivo": "Use print(list(zip(ids, cargas, status))) para exibir os registros combinados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Envolver zip(a, b, c) em list() materializa todas as tuplas combinadas de uma vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Gere a lista de tuplas combinando ids, cargas e status."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = [1, 2]\nb = ["x", "y"]\nc = [10, 20]\nprint(list(zip(a, b, c)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(zip(ids, cargas, status)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de trincas criada! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(zip(ids, cargas, status)))."],
        },
    ],
}
