# -*- coding: utf-8 -*-
"""Fase 184 — Ordenar textos pelo tamanho com sorted(..., key=len)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotulos": ["delta", "a", "alfa", "beta"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene rotulos por tamanho com sorted(rotulos, key=len) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotulos": ["delta", "a", "alfa", "beta"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene rotulos por tamanho decrescente com sorted(rotulos, key=len, reverse=True) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 184,
    "titulo": "Ordem por Tamanho",
    "conceito_logica": "Ordenar sequências de texto pelo comprimento usando key=len",
    "boas_vindas_aria": "Fase 184: passar key=len ao sorted() ordena strings pela quantidade de caracteres.",
    "missoes": [
        {
            "titulo": "Ordenar rotulos do menor para o maior tamanho com key=len",
            "objetivo": "Use print(sorted(rotulos, key=len)) para exibir os rótulos por tamanho crescente.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função len pode ser passada como chave key=len em sorted() para ordenar textos do mais curto ao mais longo."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene rotulos = [\"delta\", \"a\", \"alfa\", \"beta\"] pelo número de caracteres."]},
                {"titulo": "Exemplo neutro", "exemplo": 'palavras = ["sol", "lua", "estrela"]\nprint(sorted(palavras, key=len))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(rotulos, key=len) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rótulos ordenados por tamanho crescente! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rotulos, key=len))."],
        },
        {
            "titulo": "Ordenar rotulos do maior para o menor tamanho",
            "objetivo": "Use print(sorted(rotulos, key=len, reverse=True)) para exibir do maior para o menor.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar key=len com reverse=True coloca as strings mais longas primeiro."]},
                {"titulo": "História e contexto", "paragrafos": ["Exiba rotulos do maior para o menor tamanho."]},
                {"titulo": "Exemplo neutro", "exemplo": 'palavras = ["sol", "lua", "estrela"]\nprint(sorted(palavras, key=len, reverse=True))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(rotulos, key=len, reverse=True) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Rótulos ordenados por tamanho decrescente! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rotulos, key=len, reverse=True))."],
        },
    ],
}
