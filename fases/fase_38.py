# -*- coding: utf-8 -*-
"""Fase 38 — Criar listas transformadas com list comprehension."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "base": [2, 4, 6, 8]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma nova lista usando compreensão de listas [x * 10 for x in base] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [10, 55, 70, 25]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre leituras > 40 com list comprehension [x for x in leituras if x > 40] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 38,
    "titulo": "Gerador Compacto",
    "conceito_logica": "Transformar e filtrar listas em uma linha com list comprehension",
    "boas_vindas_aria": "Fase 38: list comprehension é um recurso muito usado no Python real para transformar listas.",
    "missoes": [
        {
            "titulo": "Multiplicar elementos em uma linha",
            "objetivo": "Use [x * 10 for x in base] e exiba a lista resultante com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A sintaxe [expressao for item in lista] cria uma nova lista aplicando a expressão em cada item."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista base = [2, 4, 6, 8] precisa ser multiplicada por 10."]},
                {"titulo": "Exemplo neutro", "exemplo": "nums = [1, 2, 3]\ndobros = [n * 2 for n in nums]\nprint(dobros)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Gere a lista multiplicada por 10 via list comprehension e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista transformada com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print([x * 10 for x in base])."],
        },
        {
            "titulo": "Filtrar itens com if na compreensão de lista",
            "objetivo": "Use [x for x in leituras if x > 40] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Adicionar um if ao final da list comprehension filtra apenas os itens que passam na condição."]},
                {"titulo": "História e contexto", "paragrafos": ["Filtre leituras = [10, 55, 70, 25] mantendo apenas valores acima de 40."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [5, 15, 25]\naltos = [v for v in vals if v > 10]\nprint(altos)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie a lista filtrada de leituras > 40 e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Filtro em list comprehension concluído! Energia atual: {energia}.",
            "dicas": ["Use [x for x in leituras if x > 40] dentro de print()."],
        },
    ],
}