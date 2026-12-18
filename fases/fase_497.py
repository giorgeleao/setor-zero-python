# -*- coding: utf-8 -*-
"""Fase 497 — Ordenar identificadores de cidade por sufixo numérico."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cidades": ["C10", "C02", "C09", "C01"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(cidades, key=lambda c: int(c[1:])) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cidades": ["C10", "C02", "C09", "C01"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba ' -> '.join(sorted(cidades, key=lambda c: int(c[1:]))) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 497,
    "titulo": "Sequência das 10 Cidades",
    "conceito_logica": "Ordenar códigos alfanuméricos pelo valor inteiro em key=lambda c: int(c[1:])",
    "boas_vindas_aria": "Fase 497: ordenar pelo número inteiro garante a trilha de C01 até C10.",
    "missoes": [
        {
            "titulo": "Ordenar cidades numericamente com key=lambda c: int(c[1:])",
            "objetivo": "Use print(sorted(cidades, key=lambda c: int(c[1:]))) para exibir as cidades.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Converter c[1:] para int() evita que 'C10' fique antes de 'C02' na ordenação."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene cidades = [\"C10\", \"C02\", \"C09\", \"C01\"] em ordem numérica."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["S10", "S2"]\nprint(sorted(xs, key=lambda s: int(s[1:])))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(cidades, key=lambda c: int(c[1:])) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Trilha numérica ordenada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(cidades, key=lambda c: int(c[1:])))."],
        },
        {
            "titulo": "Exibir a travessia completa separada por ' -> '",
            "objetivo": "Use print(\" -> \".join(sorted(cidades, key=lambda c: int(c[1:])))) para exibir a travessia.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar .join() com a ordenação numérica gera o mapa de encerramento."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre as cidades ordenadas ligadas por ' -> '."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["S10", "S2"]\nprint(" -> ".join(sorted(xs, key=lambda s: int(s[1:]))))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \" -> \".join(sorted(cidades, key=lambda c: int(c[1:]))) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Travessia exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(\" -> \".join(sorted(cidades, key=lambda c: int(c[1:]))))."],
        },
    ],
}
