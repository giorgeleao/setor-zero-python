# -*- coding: utf-8 -*-
"""Fase 207 — Filtrar e somar múltiplos de um divisor com %."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "numeros": [10, 15, 20, 25, 30], "divisor": 10}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre [n for n in numeros if n % divisor == 0] e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "numeros": [10, 15, 20, 25, 30], "divisor": 10}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some os múltiplos de divisor em numeros (sum(n for n in numeros if n % divisor == 0)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 207,
    "titulo": "Múltiplos Exatos",
    "conceito_logica": "Selecionar e somar múltiplos usando resto da divisão igual a zero (n % divisor == 0)",
    "boas_vindas_aria": "Fase 207: quando n % divisor == 0, o número é múltiplo exato do divisor.",
    "missoes": [
        {
            "titulo": "Filtrar múltiplos de divisor (10) em numeros",
            "objetivo": "Use print([n for n in numeros if n % divisor == 0]) para exibir os múltiplos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A condição n % divisor == 0 seleciona apenas os números divisíveis por divisor sem resto."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe de numeros = [10, 15, 20, 25, 30] os múltiplos de divisor = 10."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [3, 6, 8, 9]\ndiv = 3\nprint([x for x in xs if x % div == 0])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [n for n in numeros if n % divisor == 0] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Múltiplos filtrados com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print([n for n in numeros if n % divisor == 0])."],
        },
        {
            "titulo": "Somar múltiplos de divisor (10) em numeros",
            "objetivo": "Use print(sum(n for n in numeros if n % divisor == 0)) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar sum() sobre n for n in numeros if n % divisor == 0 soma apenas os múltiplos exatos."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma dos números em numeros que são múltiplos de 10."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [3, 6, 8, 9]\ndiv = 3\nprint(sum(x for x in xs if x % div == 0))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(n for n in numeros if n % divisor == 0) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma dos múltiplos calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(n for n in numeros if n % divisor == 0))."],
        },
    ],
}
