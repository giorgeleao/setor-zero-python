# -*- coding: utf-8 -*-
"""Fase 329 — Mapear índices de itens aprovados com enumerate()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [30, 85, 40, 92]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie {i: v for i, v in enumerate(sinais) if v >= 80} e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [30, 85, 40, 92]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [i for i, v in enumerate(sinais) if v >= 80] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 329,
    "titulo": "Mapa de Picos",
    "conceito_logica": "Filtrar índices e valores de picos com dict comprehension e enumerate()",
    "boas_vindas_aria": "Fase 329: {i: v for i, v in enumerate(sinais) if v >= 80} guarda apenas os picos e seus índices.",
    "missoes": [
        {
            "titulo": "Criar mapa {i: v} dos sinais com v >= 80",
            "objetivo": "Use print({i: v for i, v in enumerate(sinais) if v >= 80}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Adicionar if v >= 80 à dict comprehension com enumerate() registra apenas os índices que atingiram o corte."]},
                {"titulo": "História e contexto", "paragrafos": ["Mapeie os sinais de [30, 85, 40, 92] que são >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 50, 20]\nprint({i: v for i, v in enumerate(xs) if v >= 40})"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {i: v for i, v in enumerate(sinais) if v >= 80} usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mapa de picos criado! Energia atual: {energia}.",
            "dicas": ["Escreva print({i: v for i, v in enumerate(sinais) if v >= 80})."],
        },
        {
            "titulo": "Listar apenas os índices dos sinais com v >= 80",
            "objetivo": "Use print([i for i, v in enumerate(sinais) if v >= 80]) para exibir os índices.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma compreensão de lista com enumerate() extrai apenas os índices que satisfazem o filtro."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os índices dos sinais >= 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 50, 20]\nprint([i for i, v in enumerate(xs) if v >= 40])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [i for i, v in enumerate(sinais) if v >= 80] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Índices dos picos exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([i for i, v in enumerate(sinais) if v >= 80])."],
        },
    ],
}
