# -*- coding: utf-8 -*-
"""Fase 199 — Encapsular laço acumulador condicional dentro de uma função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [15, 60, 25, 80], "limiar": 50}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que some os valores de uma lista acima de um limiar e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [15, 60, 25, 80], "limiar": 50}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que conte quantos valores de uma lista são >= limiar e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 199,
    "titulo": "Acumulador em Função",
    "conceito_logica": "Encapsular soma e contagem condicionadas em funções reutilizáveis",
    "boas_vindas_aria": "Fase 199: colocar a lógica de acumulação dentro de funções deixa o programa modular e limpo.",
    "missoes": [
        {
            "titulo": "Somar valores acima de limiar por meio de função",
            "objetivo": "Defina somar_acima(xs, lim) retornando sum(x for x in xs if x > lim), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Definir somar_acima(xs, lim) reúne filtro e soma em uma única função clara."]},
                {"titulo": "História e contexto", "paragrafos": ["Some os valores de valores = [15, 60, 25, 80] que estão acima de limiar = 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "def soma_maior(nums, corte):\n    return sum(n for n in nums if n > corte)\n\nprint(soma_maior([10, 30, 20], 15))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina somar_acima(xs, lim), chame com valores e limiar e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma condicional encapsulada em função! Energia atual: {energia}.",
            "dicas": ["Retorne sum(x for x in xs if x > lim) na função e imprima somar_acima(valores, limiar)."],
        },
        {
            "titulo": "Contar valores >= limiar por meio de função",
            "objetivo": "Defina contar_minimo(xs, lim) retornando sum(1 for x in xs if x >= lim), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma função de contagem com limiar permite reaproveitar o mesmo teste em diferentes conjuntos."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos valores em valores são >= limiar = 50."]},
                {"titulo": "Exemplo neutro", "exemplo": "def conta_min(nums, corte):\n    return sum(1 for n in nums if n >= corte)\n\nprint(conta_min([10, 30, 20], 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina contar_minimo(xs, lim), chame com valores e limiar e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem condicional encapsulada em função! Energia atual: {energia}.",
            "dicas": ["Retorne sum(1 for x in xs if x >= lim) e imprima contar_minimo(valores, limiar)."],
        },
    ],
}
