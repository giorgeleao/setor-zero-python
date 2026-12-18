# -*- coding: utf-8 -*-
"""Fase 343 — Inverter chaves e valores de dicionários com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "aliases": {"principal": "N01", "backup": "N02"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Inverta com {v: k for k, v in aliases.items()} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "aliases": {"principal": "N01", "backup": "N02"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte inv = {v: k for k, v in aliases.items()} e exiba inv['N02'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 343,
    "titulo": "Mapa Reverso",
    "conceito_logica": "Trocar chaves e valores de dicionário com {v: k for k, v in d.items()}",
    "boas_vindas_aria": "Fase 343: inverter aliases permite descobrir o papel de um nodo a partir do código.",
    "missoes": [
        {
            "titulo": "Inverter aliases com {v: k for k, v in aliases.items()}",
            "objetivo": "Use print({v: k for k, v in aliases.items()}) para exibir o mapa invertido.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Trocar k e v em {v: k for k, v in aliases.items()} cria um dicionário de consulta reversa."]},
                {"titulo": "História e contexto", "paragrafos": ["Inverta aliases = {\"principal\": \"N01\", \"backup\": \"N02\"}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": "X", "b": "Y"}\nprint({v: k for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {v: k for k, v in aliases.items()} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa reverso criado! Energia atual: {energia}.",
            "dicas": ["Escreva print({v: k for k, v in aliases.items()})."],
        },
        {
            "titulo": "Consultar o papel de 'N02' no mapa invertido",
            "objetivo": "Monte inv = {v: k for k, v in aliases.items()} e exiba print(inv[\"N02\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com inv montado, inv[\"N02\"] retorna \"backup\" em consulta direta."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual papel corresponde ao código \"N02\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": "X", "b": "Y"}\ninv = {v: k for k, v in d.items()}\nprint(inv["Y"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte inv e imprima inv[\"N02\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Consulta reversa concluída! Energia atual: {energia}.",
            "dicas": ["Monte inv = {v: k for k, v in aliases.items()} e chame print(inv[\"N02\"])."],
        },
    ],
}
