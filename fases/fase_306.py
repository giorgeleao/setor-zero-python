# -*- coding: utf-8 -*-
"""Fase 306 — Indexar sequências em dicionário com enumerate()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "etapas": ["BOOT", "SYNC", "RUN"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {i: e for i, e in enumerate(etapas, start=1)} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "etapas": ["BOOT", "SYNC", "RUN"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte o mapa com enumerate(etapas, start=1) e exiba mapa[2] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 306,
    "titulo": "Índice por Mapa",
    "conceito_logica": "Transformar lista numerada em dicionário {índice: etapa} com enumerate()",
    "boas_vindas_aria": "Fase 306: dict comprehension com enumerate() permite consultar etapas pelo número.",
    "missoes": [
        {
            "titulo": "Criar mapa {i: e} a partir de etapas com start=1",
            "objetivo": "Use print({i: e for i, e in enumerate(etapas, start=1)}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A compreensão {i: e for i, e in enumerate(etapas, start=1)} associa cada número de etapa ao seu nome."]},
                {"titulo": "História e contexto", "paragrafos": ["Indexe etapas = [\"BOOT\", \"SYNC\", \"RUN\"] começando em 1."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["X", "Y"]\nprint({i: v for i, v in enumerate(xs, start=1)})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {i: e for i, e in enumerate(etapas, start=1)} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa de etapas criado! Energia atual: {energia}.",
            "dicas": ["Escreva print({i: e for i, e in enumerate(etapas, start=1)})."],
        },
        {
            "titulo": "Consultar a etapa de número 2 no mapa criado",
            "objetivo": "Crie mapa = {i: e for i, e in enumerate(etapas, start=1)} e exiba print(mapa[2]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com o mapa indexado, mapa[2] recupera diretamente a segunda etapa."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre qual etapa corresponde ao índice 2."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["X", "Y"]\nmapa = {i: v for i, v in enumerate(xs, start=1)}\nprint(mapa[2])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte mapa e imprima mapa[2] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Etapa 2 consultada no mapa! Energia atual: {energia}.",
            "dicas": ["Monte mapa = {i: e for i, e in enumerate(etapas, start=1)} e chame print(mapa[2])."],
        },
    ],
}
