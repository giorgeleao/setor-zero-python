# -*- coding: utf-8 -*-
"""Fase 196 — Fatiar listas em metades e trechos com slices."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "blocos": [10, 20, 30, 40, 50, 60]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a primeira metade de blocos usando fatiamento [:len(blocos)//2] e print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "blocos": [10, 20, 30, 40, 50, 60]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a segunda metade de blocos usando fatiamento [len(blocos)//2:] e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 196,
    "titulo": "Metades da Grade",
    "conceito_logica": "Dividir uma sequência em primeira e segunda metade com fatiamento e // 2",
    "boas_vindas_aria": "Fase 196: usar len(lista) // 2 como ponto de corte divide a sequência ao meio com clareza.",
    "missoes": [
        {
            "titulo": "Exibir a primeira metade de blocos com [:len(blocos)//2]",
            "objetivo": "Use print(blocos[:len(blocos) // 2]) para exibir a primeira metade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O fatiamento [:meio] pega todos os elementos do início até o índice meio (sem incluí-lo)."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe a primeira metade de blocos = [10, 20, 30, 40, 50, 60]."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [1, 2, 3, 4]\nprint(xs[:len(xs) // 2])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba blocos[:len(blocos) // 2] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Primeira metade exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(blocos[:len(blocos) // 2])."],
        },
        {
            "titulo": "Exibir a segunda metade de blocos com [len(blocos)//2:]",
            "objetivo": "Use print(blocos[len(blocos) // 2:]) para exibir a segunda metade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O fatiamento [meio:] pega os elementos a partir do índice meio até o final da lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe a segunda metade de blocos."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [1, 2, 3, 4]\nprint(xs[len(xs) // 2:])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba blocos[len(blocos) // 2:] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Segunda metade exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(blocos[len(blocos) // 2:])."],
        },
    ],
}
