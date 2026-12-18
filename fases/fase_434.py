# -*- coding: utf-8 -*-
"""Fase 434 — Unir conjuntos sem duplicatas com |."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setor_a": {"N1", "N2"},
        "setor_b": {"N2", "N3"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(setor_a | setor_b) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setor_a": {"N1", "N2"},
        "setor_b": {"N2", "N3"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(setor_a | setor_b) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 434,
    "titulo": "União de Setores",
    "conceito_logica": "Consolidar elementos únicos de dois conjuntos com |",
    "boas_vindas_aria": "Fase 434: setor_a | setor_b reúne todos os nodos distintos sem repetição.",
    "missoes": [
        {
            "titulo": "Listar em ordem a união de setor_a e setor_b",
            "objetivo": "Use print(sorted(setor_a | setor_b)) para exibir os nodos unidos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | une dois conjuntos descartando duplicatas automaticamente."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste em ordem os nodos de setor_a | setor_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(setor_a | setor_b) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "União listada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(setor_a | setor_b))."],
        },
        {
            "titulo": "Contar o total de nodos distintos na união",
            "objetivo": "Use print(len(setor_a | setor_b)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() em setor_a | setor_b mostra a cobertura total combinada."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nodos distintos existem na união."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(setor_a | setor_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Cobertura total exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(setor_a | setor_b))."],
        },
    ],
}
