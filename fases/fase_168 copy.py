# -*- coding: utf-8 -*-
"""Fase 168 — Atualizar valores de um dicionário aplicando regra condicional."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "niveis": {"A": 40, "B": 80, "C": 30},
        "bonus": 10,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie um novo dicionário somando bonus aos valores < 50 ({k: v + bonus if v < 50 else v for k, v in niveis.items()}) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "niveis": {"A": 40, "B": 80, "C": 30},
        "bonus": 10,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a soma dos valores atualizados com sum(...) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 168,
    "titulo": "Ajuste Seletivo",
    "conceito_logica": "Aplicar expressão condicional por valor dentro de dict comprehension",
    "boas_vindas_aria": "Fase 168: ajustar apenas os valores abaixo de 50 corrige pontos fracos sem mexer no resto.",
    "missoes": [
        {
            "titulo": "Somar bonus apenas aos valores < 50 em niveis",
            "objetivo": "Use print({k: v + bonus if v < 50 else v for k, v in niveis.items()}) para exibir o ajuste.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar v + bonus if v < 50 else v como valor na dict comprehension ajusta só quem atende à condição."]},
                {"titulo": "História e contexto", "paragrafos": ["Em niveis = {\"A\": 40, \"B\": 80, \"C\": 30}, some bonus = 10 apenas onde v < 50."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"x": 5, "y": 20}\nprint({k: v + 2 if v < 10 else v for k, v in d.items()})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba o dicionário ajustado de niveis com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ajuste seletivo concluído! Energia atual: {energia}.",
            "dicas": ["Use v + bonus if v < 50 else v dentro da dict comprehension."],
        },
        {
            "titulo": "Calcular soma total após o ajuste seletivo",
            "objetivo": "Monte o dicionário ajustado e exiba print(sum(ajustado.values())).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após gerar o dicionário ajustado, sum(ajustado.values()) consolida o novo total."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre a soma total dos valores de niveis após somar bonus aos menores que 50."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"x": 5, "y": 20}\nnovo = {k: v + 2 if v < 10 else v for k, v in d.items()}\nprint(sum(novo.values()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie o dicionário ajustado e imprima a soma de seus valores com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma pós-ajuste calculada! Energia atual: {energia}.",
            "dicas": ["Guarde o dicionário em ajustado e chame print(sum(ajustado.values()))."],
        },
    ],
}
