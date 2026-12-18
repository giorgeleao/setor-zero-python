# -*- coding: utf-8 -*-
"""Fase 394 — Encontrar elementos comuns entre conjuntos com &."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "grupo_a": {"N1", "N2", "N3"},
        "grupo_b": {"N2", "N3", "N4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(grupo_a & grupo_b) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "grupo_a": {"N1", "N2", "N3"},
        "grupo_b": {"N2", "N3", "N4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(grupo_a & grupo_b) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 394,
    "titulo": "Interseção de Nodos",
    "conceito_logica": "Identificar elementos em comum com & e ordenar com sorted()",
    "boas_vindas_aria": "Fase 394: grupo_a & grupo_b revela os nodos que participam dos dois grupos.",
    "missoes": [
        {
            "titulo": "Listar nodos em comum entre grupo_a e grupo_b em ordem",
            "objetivo": "Use print(sorted(grupo_a & grupo_b)) para exibir a interseção.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador & mantém apenas os elementos presentes em ambos os conjuntos."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste em ordem os nodos comuns a grupo_a e grupo_b."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a & b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(grupo_a & grupo_b) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Interseção listada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(grupo_a & grupo_b))."],
        },
        {
            "titulo": "Contar quantos nodos estão em comum com len(grupo_a & grupo_b)",
            "objetivo": "Use print(len(grupo_a & grupo_b)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre grupo_a & grupo_b indica o tamanho da sobreposição."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos nodos aparecem nos dois grupos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(len(a & b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(grupo_a & grupo_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sobreposição contabilizada! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(grupo_a & grupo_b))."],
        },
    ],
}
