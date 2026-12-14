# -*- coding: utf-8 -*-
"""Fase 29 — Encontrar o maior valor manualmente usando laço e comparação."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "picos": [34, 88, 52, 91, 67]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Percorra picos com for para encontrar o maior número e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "picos": [34, 88, 52, 91, 67]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Encontre o menor valor em picos usando laço e comparação e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 29,
    "titulo": "Rastreamento de Pico",
    "conceito_logica": "Algoritmo clássico de maior e menor valor com variável auxiliar",
    "boas_vindas_aria": "Fase 29: entender como achar o maior e o menor valor na mão fortalece sua lógica.",
    "missoes": [
        {
            "titulo": "Encontrar o maior valor em picos",
            "objetivo": "Inicie maior = picos[0], compare cada item com if item > maior: e exiba com print(maior).",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Para descobrir o maior elemento de uma lista passo a passo, guardamos o primeiro como referência e trocamos sempre que acharmos um maior.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O medidor registrou picos = [34, 88, 52, 91, 67]. Descubra o maior pico usando lógica de comparação.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "nums = [12, 45, 29]\nmaior = nums[0]\nfor n in nums:\n    if n > maior:\n        maior = n\nprint(maior)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Implemente o algoritmo do maior valor sobre picos e imprima com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pico máximo rastreado! Energia atual: {energia}.",
            "dicas": [
                "Comece com maior = picos[0] antes do laço for.",
                "Dentro do for, se x > maior:, atualize maior = x.",
            ],
        },
        {
            "titulo": "Encontrar o menor valor em picos",
            "objetivo": "Inicie menor = picos[0], compare cada item com if item < menor: e exiba com print(menor).",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O algoritmo do menor valor segue a mesma ideia, invertendo apenas a comparação para < (menor que).",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Agora identifique o menor registro na lista picos = [34, 88, 52, 91, 67].",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "nums = [12, 45, 29]\nmenor = nums[0]\nfor n in nums:\n    if n < menor:\n        menor = n\nprint(menor)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Implemente o algoritmo do menor valor sobre picos e exiba com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Menor registro identificado! Energia atual: {energia}.",
            "dicas": [
                "Comece com menor = picos[0].",
                "Compare if x < menor: e atualize menor = x.",
            ],
        },
    ],
}