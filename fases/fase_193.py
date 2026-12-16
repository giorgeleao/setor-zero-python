# -*- coding: utf-8 -*-
"""Fase 193 — Filtrar valores não nulos / não zero com condição de verdade."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [0, 45, 0, 80, 0, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os valores diferentes de zero ([s for s in sinais if s]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [0, 45, 0, 80, 0, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos itens em sinais são não zero (sum(1 for s in sinais if s)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 193,
    "titulo": "Sinais Ativos",
    "conceito_logica": "Filtrar elementos não nulos/não zero usando 'if s' em expressões",
    "boas_vindas_aria": "Fase 193: em Python, 0 avalia como falso, então 'if s' mantém apenas sinais com valor ativo.",
    "missoes": [
        {
            "titulo": "Filtrar valores não zero de sinais com if s",
            "objetivo": "Use print([s for s in sinais if s]) para exibir os sinais diferentes de zero.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Na avaliação booleana do Python, 0 é considerado falso; usar if s filtra apenas números diferentes de zero."]},
                {"titulo": "História e contexto", "paragrafos": ["Remova os zeros de sinais = [0, 45, 0, 80, 0, 30] mantendo apenas os sinais ativos."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [0, 12, 0, 5]\nprint([x for x in xs if x])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [s for s in sinais if s] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Sinais não zero filtrados! Energia atual: {energia}.",
            "dicas": ["Escreva print([s for s in sinais if s])."],
        },
        {
            "titulo": "Contar quantos sinais em sinais são diferentes de zero",
            "objetivo": "Use print(sum(1 for s in sinais if s)) para contar os sinais ativos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada s que passa em if s conta quantos elementos não zero existem."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos valores diferentes de zero aparecem em sinais."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [0, 12, 0, 5]\nprint(sum(1 for x in xs if x))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for s in sinais if s) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de sinais ativos exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for s in sinais if s))."],
        },
    ],
}
