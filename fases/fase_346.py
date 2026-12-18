# -*- coding: utf-8 -*-
"""Fase 346 — Calcular interseção de conjuntos com & e ordenar."""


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
        return "Exiba bool(grupo_a & grupo_b) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 346,
    "titulo": "Interseção de Grupos",
    "conceito_logica": "Encontrar elementos comuns entre conjuntos com & e testar presença",
    "boas_vindas_aria": "Fase 346: grupo_a & grupo_b revela os nodos compartilhados entre os dois grupos.",
    "missoes": [
        {
            "titulo": "Listar elementos comuns de grupo_a e grupo_b com sorted()",
            "objetivo": "Use print(sorted(grupo_a & grupo_b)) para exibir a interseção.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador & devolve apenas os elementos presentes em ambos os conjuntos."]},
                {"titulo": "História e contexto", "paragrafos": ["Encontre os nodos comuns entre grupo_a e grupo_b."]},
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
            "titulo": "Verificar se há interseção não vazia com bool(grupo_a & grupo_b)",
            "objetivo": "Use print(bool(grupo_a & grupo_b)) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar bool() sobre a interseção confirma se existe ao menos um item em comum."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se grupo_a e grupo_b compartilham algum nodo."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(bool(a & b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba bool(grupo_a & grupo_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Presença de interseção verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(bool(grupo_a & grupo_b))."],
        },
    ],
}
