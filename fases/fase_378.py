# -*- coding: utf-8 -*-
"""Fase 378 — Contar elementos estritamente maiores que um corte em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [10, 50, 80, 30, 95], "corte": 50}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina contar_maiores(xs, corte) retornando sum(1 for x in xs if x > corte), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [10, 50, 80, 30, 95], "corte": 50}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [x for x in valores if x > corte] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 378,
    "titulo": "Contagem Estrita",
    "conceito_logica": "Contar e listar elementos x > corte com função reutilizável",
    "boas_vindas_aria": "Fase 378: contar_maiores() ignora valores iguais ao corte e foca nos excessos.",
    "missoes": [
        {
            "titulo": "Criar contar_maiores(xs, corte) e aplicar em valores",
            "objetivo": "Defina contar_maiores(xs, corte) retornando sum(1 for x in xs if x > corte), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão sum(1 for x in xs if x > corte) conta apenas os valores estritamente acima do corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos valores em [10, 50, 80, 30, 95] são > 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "def maiores(ns, lim):\n    return sum(1 for n in ns if n > lim)\n\nprint(maiores([5, 10, 20], 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina contar_maiores(xs, corte), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Contagem estrita concluída! Energia atual: {energia}.",
            "dicas": ["Retorne sum(1 for x in xs if x > corte) e chame print(contar_maiores(valores, corte))."],
        },
        {
            "titulo": "Listar os valores estritamente maiores que corte (50)",
            "objetivo": "Use print([x for x in valores if x > corte]) para exibir os valores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma compreensão com if x > corte mostra exatamente quais leituras superaram o limite."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os valores de valores maiores que 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 10, 20]\nprint([x for x in xs if x > 10])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x for x in valores if x > corte] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valores acima do corte exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([x for x in valores if x > corte])."],
        },
    ],
}
