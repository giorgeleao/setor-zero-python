# -*- coding: utf-8 -*-
"""Fase 484 — Consolidar conjuntos com união | e ordenar."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "set_a": {"C10", "C08"},
        "set_b": {"C08", "C09"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(set_a | set_b) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "set_a": {"C10", "C08"},
        "set_b": {"C08", "C09"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(set_a | set_b) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 484,
    "titulo": "União de Malha",
    "conceito_logica": "Unir conjuntos sem duplicatas com | e ordenar com sorted()",
    "boas_vindas_aria": "Fase 484: set_a | set_b reúne todos os setores alcançados sem repetição.",
    "missoes": [
        {
            "titulo": "Unir set_a e set_b em ordem com sorted(set_a | set_b)",
            "objetivo": "Use print(sorted(set_a | set_b)) para exibir a união.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | combina dois conjuntos eliminando duplicatas automaticamente."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste em ordem todos os setores de set_a | set_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"S2", "S1"}\nb = {"S2", "S3"}\nprint(sorted(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(set_a | set_b) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Malha unida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(set_a | set_b))."],
        },
        {
            "titulo": "Contar quantos setores distintos existem na união",
            "objetivo": "Use print(len(set_a | set_b)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() em set_a | set_b contabiliza o alcance total sem contagem dupla."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos setores distintos existem em set_a | set_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"S2", "S1"}\nb = {"S2", "S3"}\nprint(len(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(set_a | set_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de setores exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(set_a | set_b))."],
        },
    ],
}
