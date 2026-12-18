# -*- coding: utf-8 -*-
"""Fase 429 — Classificar leituras com expressão condicional em compreensão."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "niveis": [30, 80, 50, 95]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba ['ALTO' if n >= 75 else 'OK' for n in niveis] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "niveis": [30, 80, 50, 95]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(1 for n in niveis if n >= 75) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 429,
    "titulo": "Rótulo de Nível",
    "conceito_logica": "Classificar cada item com 'ALTO' if n >= 75 else 'OK' em compreensão",
    "boas_vindas_aria": "Fase 429: expressões ternárias rotulam cada leitura sem perder o tamanho da lista.",
    "missoes": [
        {
            "titulo": "Rotular níveis como 'ALTO' (>= 75) ou 'OK'",
            "objetivo": "Use print([\"ALTO\" if n >= 75 else \"OK\" for n in niveis]) para exibir os rótulos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão condicional antes do for classifica cada item em um rótulo."]},
                {"titulo": "História e contexto", "paragrafos": ["Classifique niveis = [30, 80, 50, 95] com corte em 75."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = [10, 90]\nprint(["HI" if x >= 50 else "LO" for x in xs])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [\"ALTO\" if n >= 75 else \"OK\" for n in niveis] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Níveis rotulados! Energia atual: {energia}.",
            "dicas": ["Escreva print([\"ALTO\" if n >= 75 else \"OK\" for n in niveis])."],
        },
        {
            "titulo": "Contar quantos níveis ficaram como 'ALTO'",
            "objetivo": "Use print(sum(1 for n in niveis if n >= 75)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada n >= 75 contabiliza quantos canais atingiram o patamar alto."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos níveis são >= 75."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 90]\nprint(sum(1 for x in xs if x >= 50))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for n in niveis if n >= 75) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de níveis altos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for n in niveis if n >= 75))."],
        },
    ],
}
