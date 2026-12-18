# -*- coding: utf-8 -*-
"""Fase 276 — Agrupar ou acumular pares em dicionário por meio de função."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "lancamentos": [("A", 10), ("B", 20), ("A", 15)],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina somar_por_chave(pares) acumulando em dict com .get(k, 0) + v, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "lancamentos": [("A", 10), ("B", 20), ("A", 15)],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use somar_por_chave(lancamentos)['A'] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 276,
    "titulo": "Agregador por Chave",
    "conceito_logica": "Consolidar pares (chave, valor) em totais por chave dentro de função",
    "boas_vindas_aria": "Fase 276: somar_por_chave() junta múltiplos lançamentos da mesma chave em um único mapa.",
    "missoes": [
        {
            "titulo": "Criar somar_por_chave(pares) e aplicar em lancamentos",
            "objetivo": "Defina somar_por_chave(pares) acumulando d[k] = d.get(k, 0) + v e retornando d; chame com lancamentos e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Acumular d[k] = d.get(k, 0) + v para cada (k, v) em pares soma valores repetidos sob a mesma chave."]},
                {"titulo": "História e contexto", "paragrafos": ["Consolide lancamentos = [(\"A\", 10), (\"B\", 20), (\"A\", 15)] por chave."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def agrupar(ps):\n    d = {}\n    for k, v in ps:\n        d[k] = d.get(k, 0) + v\n    return d\n\nprint(agrupar([("X", 2), ("X", 3)]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina somar_por_chave(pares), chame com lancamentos e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Totais por chave consolidados! Energia atual: {energia}.",
            "dicas": ["Use d = {}, for k, v in pares: d[k] = d.get(k, 0) + v, return d."],
        },
        {
            "titulo": "Consultar o total da chave 'A' em somar_por_chave(lancamentos)",
            "objetivo": "Use print(somar_por_chave(lancamentos)[\"A\"]) para exibir o total de 'A'.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Indexar [\"A\"] diretamente sobre o retorno da função consulta o total acumulado da chave."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o total consolidado para \"A\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def agrupar(ps):\n    d = {}\n    for k, v in ps:\n        d[k] = d.get(k, 0) + v\n    return d\n\nprint(agrupar([("X", 2), ("X", 3)])["X"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba somar_por_chave(lancamentos)[\"A\"] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total da chave 'A' exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(somar_por_chave(lancamentos)[\"A\"])."],
        },
    ],
}
