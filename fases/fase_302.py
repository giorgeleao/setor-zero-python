# -*- coding: utf-8 -*-
"""Fase 302 — Calcular média sem extremos usando fatiamento após sorted()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "notas": [10, 80, 70, 90, 200]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_miolo(xs) com sorted(xs)[1:-1], chame com notas e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "notas": [10, 80, 70, 90, 200]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(notas)[1:-1] com print() para conferir os valores do miolo."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 302,
    "titulo": "Média do Miolo",
    "conceito_logica": "Descartar menor e maior valor com sorted(xs)[1:-1] antes de calcular média",
    "boas_vindas_aria": "Fase 302: remover extremos com [1:-1] reduz o impacto de leituras fora do padrão.",
    "missoes": [
        {
            "titulo": "Criar media_miolo(xs) descartando menor e maior valor",
            "objetivo": "Defina media_miolo(xs) usando miolo = sorted(xs)[1:-1] e retornando sum(miolo) / len(miolo); chame com notas e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Ordenar com sorted(xs) e fatiar [1:-1] remove o menor e o maior valor antes de calcular a média."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média do miolo de notas = [10, 80, 70, 90, 200]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def miolo_media(vs):\n    parte = sorted(vs)[1:-1]\n    return sum(parte) / len(parte)\n\nprint(miolo_media([1, 10, 20, 100]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_miolo(xs), chame com notas e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média do miolo calculada! Energia atual: {energia}.",
            "dicas": ["Faça miolo = sorted(xs)[1:-1], retorne sum(miolo) / len(miolo) e chame print(media_miolo(notas))."],
        },
        {
            "titulo": "Exibir os valores do miolo com sorted(notas)[1:-1]",
            "objetivo": "Use print(sorted(notas)[1:-1]) para exibir os elementos centrais.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Inspecionar sorted(notas)[1:-1] confirma quais valores entraram no cálculo."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os valores de notas sem o mínimo e o máximo."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [1, 10, 20, 100]\nprint(sorted(xs)[1:-1])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(notas)[1:-1] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valores do miolo exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(notas)[1:-1])."],
        },
    ],
}
