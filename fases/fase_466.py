# -*- coding: utf-8 -*-
"""Fase 466 — Somar linhas de matriz com list comprehension e sum()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "matriz": [[10, 20], [30, 40], [5, 15]],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [sum(linha) for linha in matriz] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "matriz": [[10, 20], [30, 40], [5, 15]],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(sum(linha) for linha in matriz) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 466,
    "titulo": "Totais por Linha",
    "conceito_logica": "Agregar cada linha de uma matriz com sum() e consolidar o total",
    "boas_vindas_aria": "Fase 466: [sum(linha) for linha in matriz] resume cada sub-setor de uma vez.",
    "missoes": [
        {
            "titulo": "Calcular a soma de cada linha de matriz",
            "objetivo": "Use print([sum(linha) for linha in matriz]) para exibir os totais por linha.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar sum(linha) dentro de uma list comprehension resume cada linha da matriz."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o total de cada linha em matriz."]},
                {"titulo": "Exemplo neutro", "exemplo": "m = [[1, 2], [3, 4]]\nprint([sum(r) for r in m])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [sum(linha) for linha in matriz] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Totais por linha calculados! Energia atual: {energia}.",
            "dicas": ["Escreva print([sum(linha) for linha in matriz])."],
        },
        {
            "titulo": "Calcular a soma geral de toda a matriz",
            "objetivo": "Use print(sum(sum(linha) for linha in matriz)) para exibir o total geral.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar sum(linha) para todas as linhas consolida o valor global da matriz."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todos os elementos de matriz."]},
                {"titulo": "Exemplo neutro", "exemplo": "m = [[1, 2], [3, 4]]\nprint(sum(sum(r) for r in m))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(sum(linha) for linha in matriz) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total geral da matriz calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(sum(linha) for linha in matriz))."],
        },
    ],
}
