# -*- coding: utf-8 -*-
"""Fase 444 — Encontrar elementos comuns com interseção &."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ativos": {"N1", "N2", "N3"},
        "monitorados": {"N2", "N3", "N4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(ativos & monitorados) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ativos": {"N1", "N2", "N3"},
        "monitorados": {"N2", "N3", "N4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(ativos & monitorados) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 444,
    "titulo": "Interseção Ativa",
    "conceito_logica": "Identificar nodos presentes em ambos os conjuntos usando &",
    "boas_vindas_aria": "Fase 444: ativos & monitorados revela os nodos sob vigilância em tempo real.",
    "missoes": [
        {
            "titulo": "Listar em ordem os nodos de ativos & monitorados",
            "objetivo": "Use print(sorted(ativos & monitorados)) para exibir os nodos em comum.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador & devolve apenas os elementos presentes em ambos os conjuntos."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste em ordem os nodos que estão em ativos e em monitorados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a & b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(ativos & monitorados) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Interseção listada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(ativos & monitorados))."],
        },
        {
            "titulo": "Contar quantos nodos estão na interseção",
            "objetivo": "Use print(len(ativos & monitorados)) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() em ativos & monitorados quantifica a sobreposição monitorada."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nodos existem na interseção."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a & b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(ativos & monitorados) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total da interseção exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(ativos & monitorados))."],
        },
    ],
}
