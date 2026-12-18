# -*- coding: utf-8 -*-
"""Fase 389 — Unir conjuntos sem duplicatas com |."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "canal_a": {"N1", "N2"},
        "canal_b": {"N2", "N3"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(canal_a | canal_b) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "canal_a": {"N1", "N2"},
        "canal_b": {"N2", "N3"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(canal_a | canal_b) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 389,
    "titulo": "União de Canais",
    "conceito_logica": "Combinar conjuntos com | e ordenar o resultado único",
    "boas_vindas_aria": "Fase 389: canal_a | canal_b reúne todos os nodos distintos dos dois canais.",
    "missoes": [
        {
            "titulo": "Listar nodos únicos de canal_a | canal_b em ordem",
            "objetivo": "Use print(sorted(canal_a | canal_b)) para exibir a união ordenada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | une dois conjuntos eliminando automaticamente repetições."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste em ordem os nodos presentes em canal_a ou canal_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(canal_a | canal_b) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "União ordenada exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(canal_a | canal_b))."],
        },
        {
            "titulo": "Contar quantos nodos distintos existem na união",
            "objetivo": "Use print(len(canal_a | canal_b)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre canal_a | canal_b informa o alcance total combinado."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nodos distintos existem na união."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a | b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(canal_a | canal_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total da união exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(canal_a | canal_b))."],
        },
    ],
}
