# -*- coding: utf-8 -*-
"""Fase 364 — Numerar etapas a partir de 1 com enumerate(..., start=1)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "etapas": ["CHK", "RUN", "END"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [f'{i}-{e}' for i, e in enumerate(etapas, start=1)] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "etapas": ["CHK", "RUN", "END"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba {i: e for i, e in enumerate(etapas, start=1)} com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 364,
    "titulo": "Numeração Base 1",
    "conceito_logica": "Iniciar contagem em 1 com enumerate(..., start=1) em listas e dicionários",
    "boas_vindas_aria": "Fase 364: start=1 enumera etapas no formato humano (1, 2, 3...).",
    "missoes": [
        {
            "titulo": "Formatar etapas com índice base 1 usando enumerate()",
            "objetivo": "Use print([f\"{i}-{e}\" for i, e in enumerate(etapas, start=1)]) para exibir a lista.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O parâmetro start=1 faz enumerate() começar em 1 em vez de 0."]},
                {"titulo": "História e contexto", "paragrafos": ["Numere etapas = [\"CHK\", \"RUN\", \"END\"] no formato \"i-e\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B"]\nprint([f"{i}-{x}" for i, x in enumerate(xs, start=1)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [f\"{i}-{e}\" for i, e in enumerate(etapas, start=1)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Etapas numeradas exibidas! Energia atual: {energia}.",
            "dicas": ["Escreva print([f\"{i}-{e}\" for i, e in enumerate(etapas, start=1)])."],
        },
        {
            "titulo": "Criar dicionário {i: e} com start=1",
            "objetivo": "Use print({i: e for i, e in enumerate(etapas, start=1)}) para exibir o mapa.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar dict comprehension com start=1 cria um índice posicional legível."]},
                {"titulo": "História e contexto", "paragrafos": ["Mapeie cada etapa para sua posição começando em 1."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B"]\nprint({i: x for i, x in enumerate(xs, start=1)})'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba {i: e for i, e in enumerate(etapas, start=1)} usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Mapa posicional criado! Energia atual: {energia}.",
            "dicas": ["Escreva print({i: e for i, e in enumerate(etapas, start=1)})."],
        },
    ],
}
