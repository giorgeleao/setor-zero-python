# -*- coding: utf-8 -*-
"""Fase 366 — Somar intervalos numéricos com sum(range(...))."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "inicio": 1, "fim": 6}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(range(inicio, fim)) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "inicio": 1, "fim": 6}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(range(inicio, fim, 2)) com print() para somar ímpares."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 366,
    "titulo": "Soma em Faixa",
    "conceito_logica": "Acumular sequências com sum(range(inicio, fim)) e passo",
    "boas_vindas_aria": "Fase 366: sum(range(inicio, fim)) calcula acumulados contínuos sem laço explícito.",
    "missoes": [
        {
            "titulo": "Somar intervalo range(inicio, fim) com sum()",
            "objetivo": "Use print(sum(range(inicio, fim))) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão sum(range(inicio, fim)) soma inteiros de inicio até fim - 1."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os inteiros de inicio = 1 até fim = 6 (exclusivo)."]},
                {"titulo": "Exemplo neutro", "exemplo": "print(sum(range(1, 4)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(range(inicio, fim)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma do intervalo exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(range(inicio, fim)))."],
        },
        {
            "titulo": "Somar valores com passo 2 usando range(inicio, fim, 2)",
            "objetivo": "Use print(sum(range(inicio, fim, 2))) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Informar o passo 2 em range(inicio, fim, 2) soma elementos alternados."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os valores de 1 a 5 avançando de 2 em 2."]},
                {"titulo": "Exemplo neutro", "exemplo": "print(sum(range(1, 6, 2)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(range(inicio, fim, 2)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma alternada exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(range(inicio, fim, 2)))."],
        },
    ],
}
