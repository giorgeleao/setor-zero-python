# -*- coding: utf-8 -*-
"""Fase 297 — Ordenar rótulos em ordem alfabética inversa com reverse=True."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "setores": ["Alfa", "Gama", "Beta", "Delta"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene setores em ordem inversa com sorted(setores, reverse=True) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "setores": ["Alfa", "Gama", "Beta", "Delta"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o primeiro item de sorted(setores, reverse=True) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 297,
    "titulo": "Ordem Z-A",
    "conceito_logica": "Ordenar strings de Z para A com sorted(..., reverse=True)",
    "boas_vindas_aria": "Fase 297: reverse=True também funciona em listas de texto, ordenando de Z para A.",
    "missoes": [
        {
            "titulo": "Ordenar setores de Z para A com sorted(setores, reverse=True)",
            "objetivo": "Use print(sorted(setores, reverse=True)) para exibir a lista ordenada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar reverse=True para sorted() inverte a ordem alfabética de uma lista de strings."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene setores = [\"Alfa\", \"Gama\", \"Beta\", \"Delta\"] de Z para A."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["Um", "Tres", "Dois"]\nprint(sorted(xs, reverse=True))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(setores, reverse=True) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Setores ordenados de Z para A! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(setores, reverse=True))."],
        },
        {
            "titulo": "Exibir o primeiro setor na ordem Z-A",
            "objetivo": "Use print(sorted(setores, reverse=True)[0]) para exibir o primeiro setor.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Indexar [0] após sorted(setores, reverse=True) mostra o último nome na ordem alfabética padrão."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o primeiro setor da ordenação reversa."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["Um", "Tres", "Dois"]\nprint(sorted(xs, reverse=True)[0])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(setores, reverse=True)[0] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Primeiro setor da ordem Z-A exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(setores, reverse=True)[0])."],
        },
    ],
}
