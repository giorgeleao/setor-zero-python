# -*- coding: utf-8 -*-
"""Fase 268 — Calcular totais acumulados com laço for dentro de função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "passos": [10, 20, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina acumular(xs) usando variável acc e for, retorne acc, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "passos": [10, 20, 30], "bonus": 5}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina acumular_bonus(xs, extra) somando (x + extra) em acc, chame e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 268,
    "titulo": "Acumulador em Função",
    "conceito_logica": "Implementar soma iterativa com variável acumuladora dentro de def",
    "boas_vindas_aria": "Fase 268: acumuladores dentro de funções permitem somar com regras extras a cada passo.",
    "missoes": [
        {
            "titulo": "Criar acumular(xs) com laço for e variável acc",
            "objetivo": "Defina acumular(xs) somando cada x em acc e retornando acc; chame com passos e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Iniciar acc = 0, somar acc += x no laço for e retornar acc implementa uma redução explícita."]},
                {"titulo": "História e contexto", "paragrafos": ["Acumule os valores de passos = [10, 20, 30] dentro de uma função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def somar_lista(nums):\n    total = 0\n    for n in nums:\n        total += n\n    return total\n\nprint(somar_lista([2, 4, 6]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina acumular(xs), chame com passos e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Acumulador por função executado! Energia atual: {energia}.",
            "dicas": ["Use acc = 0, for x in xs: acc += x, return acc e chame print(acumular(passos))."],
        },
        {
            "titulo": "Criar acumular_bonus(xs, extra) somando (x + extra)",
            "objetivo": "Defina acumular_bonus(xs, extra) somando (x + extra) em acc e retornando acc; chame com passos, bonus e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar x + extra a cada passo aplica um bônus fixo por elemento durante a acumulação."]},
                {"titulo": "História e contexto", "paragrafos": ["Acumule passos adicionando bonus = 5 em cada passo."]},
                {"titulo": "Exemplo neutro", "exemplo": "def somar_extra(nums, add):\n    total = 0\n    for n in nums:\n        total += (n + add)\n    return total\n\nprint(somar_extra([2, 4], 1))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina acumular_bonus(xs, extra), chame com passos, bonus e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Acumulação com bônus concluída! Energia atual: {energia}.",
            "dicas": ["Some (x + extra) em acc dentro do laço e chame print(acumular_bonus(passos, bonus))."],
        },
    ],
}
