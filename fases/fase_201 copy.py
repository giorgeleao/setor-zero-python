# -*- coding: utf-8 -*-
"""Fase 201 — Criar dicionários numerados com enumerate() e dict comprehension."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": ["Rota Alfa", "Rota Beta", "Rota Gama"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie um dicionário {idx: rota for idx, rota in enumerate(rotas)} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotas": ["Rota Alfa", "Rota Beta", "Rota Gama"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie um dicionário {idx: rota for idx, rota in enumerate(rotas, start=1)} e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 201,
    "titulo": "Índice em Mapa",
    "conceito_logica": "Mapear índices a itens com dict comprehension e enumerate()",
    "boas_vindas_aria": "Fase 201: bem-vindo à Cidade 05! Transformar uma lista em mapa numerado facilita consultas por posição.",
    "missoes": [
        {
            "titulo": "Criar mapa {idx: rota} começando em 0 com enumerate()",
            "objetivo": "Use print({idx: rota for idx, rota in enumerate(rotas)}) para exibir o dicionário.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar dict comprehension com enumerate(rotas) cria chaves numéricas ligadas a cada item."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista rotas tem [\"Rota Alfa\", \"Rota Beta\", \"Rota Gama\"]. Mapeie cada índice a sua rota."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = ["X", "Y"]\nprint({i: v for i, v in enumerate(itens)})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {idx: rota for idx, rota in enumerate(rotas)} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa com índice base 0 criado! Energia atual: {energia}.",
            "dicas": ["Escreva print({idx: rota for idx, rota in enumerate(rotas)})."],
        },
        {
            "titulo": "Criar mapa {idx: rota} começando em 1 com start=1",
            "objetivo": "Use print({idx: rota for idx, rota in enumerate(rotas, start=1)}) para numerar de 1 a 3.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar start=1 dentro de enumerate() gera chaves numéricas a partir de 1 no dicionário."]},
                {"titulo": "História e contexto", "paragrafos": ["Numere as rotas de rotas começando em 1 dentro de um dicionário."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = ["X", "Y"]\nprint({i: v for i, v in enumerate(itens, start=1)})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {idx: rota for idx, rota in enumerate(rotas, start=1)} com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Mapa com índice base 1 criado! Energia atual: {energia}.",
            "dicas": ["Escreva print({idx: rota for idx, rota in enumerate(rotas, start=1)})."],
        },
    ],
}
