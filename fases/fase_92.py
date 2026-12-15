# -*- coding: utf-8 -*-
"""Fase 92 — Calcular diferenças ou totais par a par com zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "gerado": [100, 120, 90],
        "consumido": [80, 110, 95],
    }


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Percorra zip(gerado, consumido) com for e exiba a diferença (g - c) de cada par com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "gerado": [100, 120, 90],
        "consumido": [80, 110, 95],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule o saldo total com sum(g - c for g, c in zip(gerado, consumido)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 92,
    "titulo": "Balanço Par a Par",
    "conceito_logica": "Comparar duas listas posição a posição com zip() e calcular saldos",
    "boas_vindas_aria": "Fase 92: com zip() você compara geração e consumo de cada ciclo lado a lado.",
    "missoes": [
        {
            "titulo": "Exibir saldo de cada ciclo com zip()",
            "objetivo": "Use for g, c in zip(gerado, consumido): e imprima g - c com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Parear duas listas com zip() permite calcular diferenças ou relações entre valores correspondentes."]},
                {"titulo": "História e contexto", "paragrafos": ["Temos gerado = [100, 120, 90] e consumido = [80, 110, 95]."]},
                {"titulo": "Exemplo neutro", "exemplo": "ent = [10, 20]\nsai = [7, 25]\nfor e, s in zip(ent, sai):\n    print(e - s)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra zip(gerado, consumido) e imprima g - c para cada par com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Saldos par a par exibidos! Energia atual: {energia}.",
            "dicas": ["Use for g, c in zip(gerado, consumido): e print(g - c)."],
        },
        {
            "titulo": "Somar saldo líquido de todos os ciclos",
            "objetivo": "Use print(sum(g - c for g, c in zip(gerado, consumido))) para mostrar o saldo final.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar uma expressão geradora com zip() e sum() consolida o saldo total de várias etapas."]},
                {"titulo": "História e contexto", "paragrafos": ["Some todas as diferenças g - c entre gerado e consumido."]},
                {"titulo": "Exemplo neutro", "exemplo": "ent = [10, 20]\nsai = [7, 25]\nprint(sum(e - s for e, s in zip(ent, sai)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Calcule e exiba a soma de g - c em zip(gerado, consumido) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Saldo líquido consolidado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(g - c for g, c in zip(gerado, consumido)))."],
        },
    ],
}