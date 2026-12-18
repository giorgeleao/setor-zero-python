# -*- coding: utf-8 -*-
"""Fase 439 — Combinar índice e valor em compreensão com enumerate()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [10, 25, 40]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [(i, v * 2) for i, v in enumerate(sinais)] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [10, 25, 40]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(i * v for i, v in enumerate(sinais)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 439,
    "titulo": "Ponderação por Índice",
    "conceito_logica": "Usar índice de enumerate() em transformações e somas ponderadas",
    "boas_vindas_aria": "Fase 439: enumerate(sinais) permite escalar ou ponderar cada sinal pela sua posição.",
    "missoes": [
        {
            "titulo": "Gerar pares (i, v * 2) a partir de sinais",
            "objetivo": "Use print([(i, v * 2) for i, v in enumerate(sinais)]) para exibir os pares.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A compreensão pode construir tuplas (i, v * 2) preservando a posição original."]},
                {"titulo": "História e contexto", "paragrafos": ["Dobre cada valor de sinais mantendo seu índice."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [3, 7]\nprint([(i, v * 2) for i, v in enumerate(xs)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [(i, v * 2) for i, v in enumerate(sinais)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pares ponderados gerados! Energia atual: {energia}.",
            "dicas": ["Escreva print([(i, v * 2) for i, v in enumerate(sinais)])."],
        },
        {
            "titulo": "Calcular a soma ponderada por índice sum(i * v)",
            "objetivo": "Use print(sum(i * v for i, v in enumerate(sinais))) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Multiplicar i * v dentro de sum() calcula uma soma ponderada pela posição."]},
                {"titulo": "História e contexto", "paragrafos": ["Some i * v para todos os elementos de sinais."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [3, 7]\nprint(sum(i * v for i, v in enumerate(xs)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(i * v for i, v in enumerate(sinais)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma ponderada calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(i * v for i, v in enumerate(sinais)))."],
        },
    ],
}
