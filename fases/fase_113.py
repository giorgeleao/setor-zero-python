# -*- coding: utf-8 -*-
"""Fase 113 — Aplicar correções ou bônus condicionais em listas de números."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "potencias": [20, 50, 80]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Aplique um ajuste (ex.: [p + 10 if p < 60 else p for p in potencias]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "potencias": [20, 50, 80]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some os valores ajustados de potencias e exiba o total com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 113,
    "titulo": "Ajuste Seletivo",
    "conceito_logica": "Transformar apenas os elementos que atendem a uma condição em listas",
    "boas_vindas_aria": "Fase 113: ajustar apenas o que está abaixo da faixa mantém os demais valores intactos.",
    "missoes": [
        {
            "titulo": "Reforçar potências menores que 60 em +10",
            "objetivo": "Use [p + 10 if p < 60 else p for p in potencias] e exiba a lista ajustada com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar if / else antes do for em uma list comprehension permite alterar certos itens e manter os outros."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista potencias tem [20, 50, 80]. Eleve em +10 apenas os valores abaixo de 60."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [5, 15, 25]\nprint([n + 5 if n < 10 else n for n in nums])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ajuste valores < 60 somando 10 em potencias e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Potências ajustadas seletivamente! Energia atual: {energia}.",
            "dicas": ["Use [p + 10 if p < 60 else p for p in potencias] dentro de print()."],
        },
        {
            "titulo": "Somar potências após o ajuste seletivo",
            "objetivo": "Calcule sum(p + 10 if p < 60 else p for p in potencias) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar uma expressão condicional diretamente dentro de sum() totaliza valores já corrigidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a potência total após somar +10 nas unidades abaixo de 60."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [5, 15]\nprint(sum(n + 5 if n < 10 else n for n in nums))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba a soma das potências ajustadas com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total pós-ajuste calculado! Energia atual: {energia}.",
            "dicas": ["Envolva a expressão com sum(...) dentro de print()."],
        },
    ],
}