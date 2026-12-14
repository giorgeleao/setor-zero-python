# -*- coding: utf-8 -*-
"""Fase 24 — Resumir listas numéricas com sum(), min() e max()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras_kw": [45, 70, 30, 95]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use sum(leituras_kw) e exiba o total com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras_kw": [45, 70, 30, 95]}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Exiba o menor valor com min(leituras_kw) e o maior com max(leituras_kw) usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 24,
    "titulo": "Métricas da Subestação",
    "conceito_logica": "Calcular soma, mínimo e máximo de listas com sum(), min() e max()",
    "boas_vindas_aria": "Fase 24: o Python oferece funções prontas para resumir listas de números.",
    "missoes": [
        {
            "titulo": "Somar toda a lista com sum()",
            "objetivo": "Use print(sum(leituras_kw)) para mostrar a soma dos valores.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "A função sum(lista) soma automaticamente todos os números dentro de uma lista.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A subestação registrou leituras_kw = [45, 70, 30, 95] nas últimas horas.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "gastos = [12, 18, 20]\nprint(sum(gastos))",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Exiba a soma de leituras_kw usando print(sum(leituras_kw)).",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma da subestação exibida! Energia atual: {energia}.",
            "dicas": [
                "Passe leituras_kw dentro de sum(...).",
                "Envolva com print(...) para exibir.",
            ],
        },
        {
            "titulo": "Encontrar extremos com min() e max()",
            "objetivo": "Imprima o menor valor com min(leituras_kw) e o maior com max(leituras_kw) em duas linhas.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "As funções min(lista) e max(lista) encontram rapidamente o menor e o maior elemento de uma lista.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O operador precisa saber qual foi o vale (mínimo) e o pico (máximo) em leituras_kw.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "dados = [8, 25, 14]\nprint(min(dados))\nprint(max(dados))",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use print(min(leituras_kw)) e print(max(leituras_kw)) para mostrar os dois extremos.",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Extremos registrados! Energia atual: {energia}.",
            "dicas": [
                "Chame print() uma vez para min(leituras_kw) e outra vez para max(leituras_kw).",
            ],
        },
    ],
}