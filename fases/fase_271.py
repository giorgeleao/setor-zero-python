# -*- coding: utf-8 -*-
"""Fase 271 — Encontrar elementos comuns entre conjuntos com &."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ativos_a": {"N1", "N2", "N3"},
        "ativos_b": {"N2", "N3", "N4"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a interseção ativos_a & ativos_b usando print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "ativos_a": {"N1", "N2", "N3"},
        "ativos_b": {"N2", "N3", "N4"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(ativos_a & ativos_b) com print() para listar os comuns em ordem."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 271,
    "titulo": "Interseção de Nodos",
    "conceito_logica": "Descobrir itens compartilhados entre dois conjuntos usando & e sorted()",
    "boas_vindas_aria": "Fase 271: o operador & isola apenas os elementos presentes nos dois conjuntos ao mesmo tempo.",
    "missoes": [
        {
            "titulo": "Exibir elementos em comum com ativos_a & ativos_b",
            "objetivo": "Use print(ativos_a & ativos_b) para exibir a interseção.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A interseção ativos_a & ativos_b mantém somente os identificadores que aparecem em ambos os conjuntos."]},
                {"titulo": "História e contexto", "paragrafos": ["Compare ativos_a = {\"N1\", \"N2\", \"N3\"} e ativos_b = {\"N2\", \"N3\", \"N4\"}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y"}\nb = {"Y", "Z"}\nprint(a & b)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba ativos_a & ativos_b usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Interseção de conjuntos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(ativos_a & ativos_b)."],
        },
        {
            "titulo": "Listar elementos comuns em ordem com sorted(ativos_a & ativos_b)",
            "objetivo": "Use print(sorted(ativos_a & ativos_b)) para exibir a lista ordenada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Conjuntos não garantem ordem fixa; passar ativos_a & ativos_b para sorted() padroniza a saída."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os nodos comuns ordenados alfabeticamente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"Z", "Y"}\nb = {"Y", "Z"}\nprint(sorted(a & b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(ativos_a & ativos_b) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Nodos comuns ordenados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(ativos_a & ativos_b))."],
        },
    ],
}
