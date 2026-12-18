# -*- coding: utf-8 -*-
"""Fase 208 — Filtrar e transformar dicionários com dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": {"R1": 40, "R2": 90, "R3": 25},
        "corte": 35,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {k: v for k, v in rotas.items() if v > corte} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": {"R1": 40, "R2": 90, "R3": 25},
        "corte": 35,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {k: v * 2 for k, v in rotas.items() if v > corte} e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 208,
    "titulo": "Mapa Seletivo",
    "conceito_logica": "Filtrar e transformar valores de dicionário em uma dict comprehension",
    "boas_vindas_aria": "Fase 208: dict comprehension permite filtrar por condição e ajustar o valor ao mesmo tempo.",
    "missoes": [
        {
            "titulo": "Filtrar rotas com valor > corte (35) em dicionário",
            "objetivo": "Use print({k: v for k, v in rotas.items() if v > corte}) para exibir o mapa filtrado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com {k: v for k, v in rotas.items() if v > corte}, apenas as chaves com valor acima de corte entram no dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Filtre de rotas = {\"R1\": 40, \"R2\": 90, \"R3\": 25} os itens com valor > corte = 35."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10, "b": 30}\nprint({k: v for k, v in d.items() if v > 15})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v for k, v in rotas.items() if v > corte} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa seletivo criado! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v for k, v in rotas.items() if v > corte})."],
        },
        {
            "titulo": "Dobrar valor (v * 2) das rotas acima de corte (35)",
            "objetivo": "Use print({k: v * 2 for k, v in rotas.items() if v > corte}) para exibir os valores dobrados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar v * 2 como valor na dict comprehension aplica a multiplicação apenas aos itens que passam no if."]},
                {"titulo": "História e contexto", "paragrafos": ["Para as rotas com valor > 35, dobre o valor associado a cada chave."]},
                {"titulo": "Exemplo neutro", "exemplo": 'd = {"a": 10, "b": 30}\nprint({k: v * 2 for k, v in d.items() if v > 15})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {k: v * 2 for k, v in rotas.items() if v > corte} com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valores filtrados dobrados com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print({k: v * 2 for k, v in rotas.items() if v > corte})."],
        },
    ],
}
