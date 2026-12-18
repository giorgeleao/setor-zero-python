# -*- coding: utf-8 -*-
"""Fase 283 — Gerar contagens regressivas com range(inicio, fim, -passo)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "inicio": 30, "fim": 0, "passo": 10}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba list(range(inicio, fim, -passo)) com print() para gerar a contagem regressiva."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "inicio": 30, "fim": 0, "passo": 10}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(range(inicio, fim, -passo)) com print() para somar a regressão."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 283,
    "titulo": "Contagem Regressiva",
    "conceito_logica": "Produzir sequências decrescentes com passo negativo em range()",
    "boas_vindas_aria": "Fase 283: um passo negativo em range(inicio, fim, -passo) desce até antes de fim.",
    "missoes": [
        {
            "titulo": "Gerar contagem regressiva com list(range(inicio, fim, -passo))",
            "objetivo": "Use print(list(range(inicio, fim, -passo))) para exibir a lista.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com passo negativo, range(inicio, fim, -passo) decrementa de inicio até o próximo valor maior que fim."]},
                {"titulo": "História e contexto", "paragrafos": ["Gere a regressão de inicio = 30 até fim = 0 caindo de passo = 10."]},
                {"titulo": "Exemplo neutro", "exemplo": "print(list(range(15, 0, -5)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(range(inicio, fim, -passo)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Contagem regressiva gerada! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(range(inicio, fim, -passo)))."],
        },
        {
            "titulo": "Somar valores da contagem regressiva com sum()",
            "objetivo": "Use print(sum(range(inicio, fim, -passo))) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar range(inicio, fim, -passo) para sum() acumula todos os termos da regressão."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma da contagem regressiva."]},
                {"titulo": "Exemplo neutro", "exemplo": "print(sum(range(15, 0, -5)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(range(inicio, fim, -passo)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma da regressão calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(range(inicio, fim, -passo)))."],
        },
    ],
}
