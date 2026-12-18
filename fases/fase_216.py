# -*- coding: utf-8 -*-
"""Fase 216 — Aplicar condição ternária nos valores de uma dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "niveis": {"Norte": 40, "Sul": 85, "Leste": 60},
        "meta": 70,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {k: (v + 10 if v < meta else v) for k, v in niveis.items()} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "niveis": {"Norte": 40, "Sul": 85, "Leste": 60},
        "meta": 70,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {k: (v >= meta) for k, v in niveis.items()} e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 216,
    "titulo": "Ajuste Condicional",
    "conceito_logica": "Usar expressão condicional (a if cond else b) dentro de dict comprehension",
    "boas_vindas_aria": "Fase 216: expressões condicionais em dict comprehension ajustam apenas os valores que precisam de reforço.",
    "missoes": [
        {
            "titulo": "Somar 10 aos valores de niveis abaixo de meta (70)",
            "objetivo": "Use print({k: (v + 10 if v < meta else v) for k, v in niveis.items()}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão (v + 10 if v < meta else v) reforça apenas valores menores que meta e mantém os demais."]},
                {"titulo": "História e contexto", "paragrafos": ["Em niveis, some 10 aos valores menores que meta = 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 5, "b": 20}\nprint({k: (v + 2 if v < 10 else v) for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: (v + 10 if v < meta else v) for k, v in niveis.items()} com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Valores abaixo da meta reforçados! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: (v + 10 if v < meta else v) for k, v in niveis.items()})."],
        },
        {
            "titulo": "Mapear cada chave de niveis para booleano (v >= meta)",
            "objetivo": "Use print({k: (v >= meta) for k, v in niveis.items()}) para exibir o mapa booleano.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar v >= meta como valor na dict comprehension gera um resumo booleano por chave."]},
                {"titulo": "História e contexto", "paragrafos": ["Crie um dicionário indicando se cada setor de niveis atinge meta = 70."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 5, "b": 20}\nprint({k: (v >= 10) for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: (v >= meta) for k, v in niveis.items()} com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Mapa booleano criado com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: (v >= meta) for k, v in niveis.items()})."],
        },
    ],
}
