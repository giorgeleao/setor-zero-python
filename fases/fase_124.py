# -*- coding: utf-8 -*-
"""Fase 124 — Calcular percentual atingido e média de valores."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "atual": 150, "meta": 200}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule o percentual (atual / meta) * 100 e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "notas": [80, 90, 70]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a média de notas usando sum(notas) / len(notas) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 124,
    "titulo": "Indicadores de Desempenho",
    "conceito_logica": "Calcular percentuais de meta e médias aritméticas com segurança",
    "boas_vindas_aria": "Fase 124: percentuais e médias transformam números brutos em indicadores claros.",
    "missoes": [
        {
            "titulo": "Calcular percentual da meta atingida",
            "objetivo": "Use print((atual / meta) * 100) para exibir a porcentagem atingida.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir o valor atual pela meta e multiplicar por 100 expressa o progresso em percentual."]},
                {"titulo": "História e contexto", "paragrafos": ["Com atual = 150 e meta = 200, calcule qual percentual da meta foi alcançado."]},
                {"titulo": "Exemplo neutro", "exemplo": "feito = 50\ntotal = 100\nprint((feito / total) * 100)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule (atual / meta) * 100 e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Percentual de meta calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print((atual / meta) * 100)."],
        },
        {
            "titulo": "Calcular média aritmética da lista notas",
            "objetivo": "Use print(sum(notas) / len(notas)) para exibir a média.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A média aritmética de uma lista é a soma dos elementos (sum) dividida pela quantidade (len)."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média das leituras em notas = [80, 90, 70]."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [10, 20, 30]\nprint(sum(vals) / len(vals))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule sum(notas) / len(notas) e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Média calculada com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(notas) / len(notas))."],
        },
    ],
}