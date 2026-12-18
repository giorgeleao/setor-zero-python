# -*- coding: utf-8 -*-
"""Fase 498 — Consolidar soma ponderada de pares (valor, peso) em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "itens": [(100, 2), (80, 3), (90, 1)]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina soma_pond(xs) retornando sum(v * p for v, p in xs), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "itens": [(100, 2), (80, 3), (90, 1)]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sum(p for _, p in itens) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 498,
    "titulo": "Balanço de Núcleo",
    "conceito_logica": "Desempacotar pares (valor, peso) em função de agregação",
    "boas_vindas_aria": "Fase 498: soma_pond() consolida o peso acumulado de todo o ciclo.",
    "missoes": [
        {
            "titulo": "Criar soma_pond(xs) e calcular sobre itens",
            "objetivo": "Defina soma_pond(xs) retornando sum(v * p for v, p in xs), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Desempacotar (v, p) dentro de sum() calcula o total ponderado sem loops manuais."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma ponderada de itens = [(100, 2), (80, 3), (90, 1)]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def sp(ps):\n    return sum(v * p for v, p in ps)\n\nprint(sp([(10, 2), (5, 4)]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina soma_pond(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma ponderada calculada! Energia atual: {energia}.",
            "dicas": ["Retorne sum(v * p for v, p in xs) e chame print(soma_pond(itens))."],
        },
        {
            "titulo": "Somar apenas os pesos com sum(p for _, p in itens)",
            "objetivo": "Use print(sum(p for _, p in itens)) para exibir o total de pesos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar '_' ignora o primeiro elemento da tupla quando só o peso importa."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todos os pesos de itens."]},
                {"titulo": "Exemplo neutro", "exemplo": "ps = [(10, 2), (5, 4)]\nprint(sum(p for _, p in ps))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(p for _, p in itens) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de pesos exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(p for _, p in itens))."],
        },
    ],
}
