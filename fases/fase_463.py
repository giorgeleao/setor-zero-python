# -*- coding: utf-8 -*-
"""Fase 463 — Escalar valores de dicionário com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cotas": {"A": 10, "B": 20, "C": 30},
        "fator": 2,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {k: v * fator for k, v in cotas.items()} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "cotas": {"A": 10, "B": 20, "C": 30},
        "fator": 2,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(v * fator for v in cotas.values()) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 463,
    "titulo": "Escala de Cotas",
    "conceito_logica": "Multiplicar valores de um mapa por fator usando dict comprehension",
    "boas_vindas_aria": "Fase 463: {k: v * fator for k, v in cotas.items()} amplia o lote proporcionalmente.",
    "missoes": [
        {
            "titulo": "Multiplicar cada cota por fator (2)",
            "objetivo": "Use print({k: v * fator for k, v in cotas.items()}) para exibir as cotas escaladas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dict comprehension aplica v * fator em cada entrada preservando as chaves."]},
                {"titulo": "História e contexto", "paragrafos": ["Escale cotas multiplicando por fator = 2."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"X": 3, "Y": 4}\nprint({k: v * 2 for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v * fator for k, v in cotas.items()} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Cotas escaladas! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v * fator for k, v in cotas.items()})."],
        },
        {
            "titulo": "Somar o total das cotas após o fator",
            "objetivo": "Use print(sum(v * fator for v in cotas.values())) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar v * fator sobre .values() calcula o volume escalado sem criar dicionário extra."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todas as cotas multiplicadas por fator = 2."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"X": 3, "Y": 4}\nprint(sum(v * 2 for v in d.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(v * fator for v in cotas.values()) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total escalado calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(v * fator for v in cotas.values()))."],
        },
    ],
}
