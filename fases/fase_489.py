# -*- coding: utf-8 -*-
"""Fase 489 — Formatar itens numerados com enumerate() em compreensão."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "etapas": ["BOOT", "SYNC", "LOCK"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [f'{i+1}:{e}' for i, e in enumerate(etapas)] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "etapas": ["BOOT", "SYNC", "LOCK"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba ' -> '.join(etapas) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 489,
    "titulo": "Roteiro Numerado",
    "conceito_logica": "Numerar etapas com i + 1 em enumerate() e encadear com .join()",
    "boas_vindas_aria": "Fase 489: numerar as etapas prepara a sequência final de encerramento.",
    "missoes": [
        {
            "titulo": "Gerar rótulos numerados '1:BOOT', '2:SYNC', '3:LOCK'",
            "objetivo": "Use print([f\"{i + 1}:{e}\" for i, e in enumerate(etapas)]) para exibir o roteiro.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 ao índice de enumerate() cria numeração humana começando em 1."]},
                {"titulo": "História e contexto", "paragrafos": ["Numere as etapas de etapas = [\"BOOT\", \"SYNC\", \"LOCK\"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B"]\nprint([f"{i + 1}:{x}" for i, x in enumerate(xs)])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [f\"{i + 1}:{e}\" for i, e in enumerate(etapas)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Roteiro numerado! Energia atual: {energia}.",
            "dicas": ["Escreva print([f\"{i + 1}:{e}\" for i, e in enumerate(etapas)])."],
        },
        {
            "titulo": "Exibir a cadeia de etapas separada por ' -> '",
            "objetivo": "Use print(\" -> \".join(etapas)) para exibir a sequência.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar \" -> \".join(etapas) resume a transição de estados em uma linha."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre as etapas ligadas por ' -> '."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["A", "B"]\nprint(" -> ".join(xs))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba \" -> \".join(etapas) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Cadeia de etapas exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(\" -> \".join(etapas))."],
        },
    ],
}
