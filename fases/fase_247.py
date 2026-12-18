# -*- coding: utf-8 -*-
"""Fase 247 — Ordenar strings pelo tamanho com key=len."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotulos": ["Norte", "Leste", "Oeste", "Sul"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene rotulos pelo tamanho com sorted(rotulos, key=len) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotulos": ["Norte", "Leste", "Oeste", "Sul"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o primeiro item de sorted(rotulos, key=len) (menor tamanho) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 247,
    "titulo": "Ordenar por Tamanho",
    "conceito_logica": "Ordenar palavras pelo número de caracteres usando key=len",
    "boas_vindas_aria": "Fase 247: key=len ordena as palavras da mais curta para a mais longa.",
    "missoes": [
        {
            "titulo": "Ordenar rotulos pelo tamanho com sorted(rotulos, key=len)",
            "objetivo": "Use print(sorted(rotulos, key=len)) para exibir os rótulos ordenados por tamanho.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar key=len faz sorted() comparar cada palavra pelo seu comprimento (len(palavra))."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene rotulos = [\"Norte\", \"Leste\", \"Oeste\", \"Sul\"] do menor para o maior tamanho."]},
                {"titulo": "Exemplo neutro", "exemplo": 'palavras = ["sol", "estrela", "lua"]\nprint(sorted(palavras, key=len))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(rotulos, key=len) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rótulos ordenados por tamanho! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rotulos, key=len))."],
        },
        {
            "titulo": "Exibir o rótulo mais curto com sorted(rotulos, key=len)[0]",
            "objetivo": "Use print(sorted(rotulos, key=len)[0]) para exibir o menor rótulo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Pegar o índice [0] após sorted(rotulos, key=len) devolve o rótulo mais curto."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o rótulo de menor tamanho em rotulos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'palavras = ["sol", "estrela", "lua"]\nprint(sorted(palavras, key=len)[0])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(rotulos, key=len)[0] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Rótulo mais curto exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rotulos, key=len)[0])."],
        },
    ],
}
