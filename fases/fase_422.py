# -*- coding: utf-8 -*-
"""Fase 422 — Calcular média aparada sem min() e max() em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [10, 50, 60, 70, 200]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_aparada(xs) com s = sorted(xs)[1:-1] retornando sum(s) / len(s), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [10, 50, 60, 70, 200]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(amostras)[1:-1] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 422,
    "titulo": "Média Aparada",
    "conceito_logica": "Descartar menor e maior valor com [1:-1] antes de calcular a média",
    "boas_vindas_aria": "Fase 422: media_aparada() reduz o impacto de leituras extremas na telemetria.",
    "missoes": [
        {
            "titulo": "Criar media_aparada(xs) e calcular sobre amostras",
            "objetivo": "Defina media_aparada(xs) com s = sorted(xs)[1:-1] retornando sum(s) / len(s), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar e fatiar [1:-1] remove o menor e o maior valor antes da média."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média aparada de amostras = [10, 50, 60, 70, 200]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def mapar(vs):\n    s = sorted(vs)[1:-1]\n    return sum(s) / len(s)\n\nprint(mapar([1, 5, 6, 99]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_aparada(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média aparada calculada! Energia atual: {energia}.",
            "dicas": ["Faça s = sorted(xs)[1:-1], retorne sum(s) / len(s) e chame print(media_aparada(amostras))."],
        },
        {
            "titulo": "Exibir o núcleo restante com sorted(amostras)[1:-1]",
            "objetivo": "Use print(sorted(amostras)[1:-1]) para exibir os valores centrais.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Inspecionar sorted(amostras)[1:-1] confirma quais extremos foram descartados."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os valores restantes após remover o mínimo e o máximo."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [1, 5, 6, 99]\nprint(sorted(xs)[1:-1])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(amostras)[1:-1] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Núcleo da série exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(amostras)[1:-1])."],
        },
    ],
}
