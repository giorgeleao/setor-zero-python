# -*- coding: utf-8 -*-
"""Fase 198 — Somar valores correspondentes entre dois dicionários."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "m1": {"Norte": 40, "Sul": 30},
        "m2": {"Norte": 25, "Sul": 50},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {k: m1[k] + m2[k] for k in m1} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "m1": {"Norte": 40, "Sul": 30},
        "m2": {"Norte": 25, "Sul": 50},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a soma total de m1[k] + m2[k] para todas as chaves de m1 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 198,
    "titulo": "Soma de Mapas",
    "conceito_logica": "Somar valores de chaves correspondentes entre dois dicionários",
    "boas_vindas_aria": "Fase 198: somar m1[k] + m2[k] por chave consolida dois mapas paralelos em um só.",
    "missoes": [
        {
            "titulo": "Criar dicionário somando m1[k] + m2[k] para cada chave k",
            "objetivo": "Use print({k: m1[k] + m2[k] for k in m1}) para exibir o dicionário somado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Iterar sobre as chaves k de m1 e calcular m1[k] + m2[k] cria um novo dicionário com os totais por chave."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os valores correspondentes de m1 = {\"Norte\": 40, \"Sul\": 30} e m2 = {\"Norte\": 25, \"Sul\": 50}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"x": 10, "y": 20}\nb = {"x": 5, "y": 15}\nprint({k: a[k] + b[k] for k in a})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: m1[k] + m2[k] for k in m1} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapas somados por chave! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: m1[k] + m2[k] for k in m1})."],
        },
        {
            "titulo": "Exibir soma geral de m1[k] + m2[k] em todas as chaves",
            "objetivo": "Use print(sum(m1[k] + m2[k] for k in m1)) para exibir o total geral.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar m1[k] + m2[k] dentro de sum() agrega todos os valores dos dois mapas em um único número."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o total combinado de m1 e m2."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"x": 10, "y": 20}\nb = {"x": 5, "y": 15}\nprint(sum(a[k] + b[k] for k in a))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(m1[k] + m2[k] for k in m1) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total combinado de m1 e m2 exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(m1[k] + m2[k] for k in m1))."],
        },
    ],
}
