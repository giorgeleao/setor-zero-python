# -*- coding: utf-8 -*-
"""Fase 246 — Unir conjuntos com | e contar elementos únicos com len()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "grupo_a": {"R1", "R2"},
        "grupo_b": {"R2", "R3", "R4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a união grupo_a | grupo_b usando print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "grupo_a": {"R1", "R2"},
        "grupo_b": {"R2", "R3", "R4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(grupo_a | grupo_b) com print() para mostrar quantos elementos únicos existem na união."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 246,
    "titulo": "União de Conjuntos",
    "conceito_logica": "Combinar conjuntos com | sem duplicatas e medir tamanho com len()",
    "boas_vindas_aria": "Fase 246: o operador | reúne todos os itens de dois conjuntos sem repetir nenhum.",
    "missoes": [
        {
            "titulo": "Exibir união entre grupo_a e grupo_b com grupo_a | grupo_b",
            "objetivo": "Use print(grupo_a | grupo_b) para exibir os elementos unidos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | entre conjuntos retorna todos os elementos presentes em grupo_a, em grupo_b ou em ambos, sem duplicar."]},
                {"titulo": "História e contexto", "paragrafos": ["Una grupo_a = {\"R1\", \"R2\"} e grupo_b = {\"R2\", \"R3\", \"R4\"}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(a | b)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba grupo_a | grupo_b usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "União de conjuntos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(grupo_a | grupo_b)."],
        },
        {
            "titulo": "Contar quantos elementos únicos existem em grupo_a | grupo_b",
            "objetivo": "Use print(len(grupo_a | grupo_b)) para exibir a quantidade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len(grupo_a | grupo_b) conta quantos elementos distintos existem na união."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe o total de elementos únicos na união de grupo_a e grupo_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(grupo_a | grupo_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de elementos únicos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(grupo_a | grupo_b))."],
        },
    ],
}
