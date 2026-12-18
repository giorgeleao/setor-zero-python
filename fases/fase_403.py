# -*- coding: utf-8 -*-
"""Fase 403 — Converter métricas em flags booleanas com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "saude": {"CPU": 88, "RAM": 45, "NET": 92},
        "limite": 70,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {k: v >= limite for k, v in saude.items()} com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "saude": {"CPU": 88, "RAM": 45, "NET": 92},
        "limite": 70,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(1 for v in saude.values() if v >= limite) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 403,
    "titulo": "Flags de Saúde",
    "conceito_logica": "Transformar valores numéricos de dicionário em flags booleanas",
    "boas_vindas_aria": "Fase 403: {k: v >= limite for k, v in saude.items()} resume o status por módulo.",
    "missoes": [
        {
            "titulo": "Gerar mapa booleano de saúde com v >= limite (70)",
            "objetivo": "Use print({k: v >= limite for k, v in saude.items()}) para exibir as flags.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em dict comprehension, o valor pode ser uma expressão booleana como v >= limite."]},
                {"titulo": "História e contexto", "paragrafos": ["Classifique cada módulo de saude como True ou False frente a limite = 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 90, "B": 20}\nprint({k: v >= 50 for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v >= limite for k, v in saude.items()} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Flags de saúde geradas! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v >= limite for k, v in saude.items()})."],
        },
        {
            "titulo": "Contar quantos módulos atingiram o limite",
            "objetivo": "Use print(sum(1 for v in saude.values() if v >= limite)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada v >= limite contabiliza quantos módulos estão saudáveis."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos módulos de saude estão >= 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"A": 90, "B": 20}\nprint(sum(1 for v in d.values() if v >= 50))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for v in saude.values() if v >= limite) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Módulos saudáveis contabilizados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for v in saude.values() if v >= limite))."],
        },
    ],
}
