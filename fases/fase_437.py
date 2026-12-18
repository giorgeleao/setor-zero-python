# -*- coding: utf-8 -*-
"""Fase 437 — Ordenar identificadores por tamanho usando key=len."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotulos": ["telemetria", "io", "cpu", "radar"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(rotulos, key=len) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "rotulos": ["telemetria", "io", "cpu", "radar"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(rotulos, key=len) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 437,
    "titulo": "Ordenação por Largura",
    "conceito_logica": "Usar key=len em sorted() e max() para comparar tamanho de strings",
    "boas_vindas_aria": "Fase 437: key=len organiza os rótulos do mais curto ao mais longo.",
    "missoes": [
        {
            "titulo": "Ordenar rotulos do menor para o maior comprimento",
            "objetivo": "Use print(sorted(rotulos, key=len)) para exibir a lista ordenada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar key=len para sorted() ordena strings pelo número de caracteres."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene rotulos por tamanho crescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["longo", "a", "meio"]\nprint(sorted(xs, key=len))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(rotulos, key=len) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rótulos ordenados por tamanho! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rotulos, key=len))."],
        },
        {
            "titulo": "Identificar o rótulo mais longo com max(rotulos, key=len)",
            "objetivo": "Use print(max(rotulos, key=len)) para exibir o maior rótulo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função max(rotulos, key=len) devolve a string com maior comprimento."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual item de rotulos ocupa mais caracteres."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["longo", "a", "meio"]\nprint(max(xs, key=len))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(rotulos, key=len) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Maior rótulo identificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(rotulos, key=len))."],
        },
    ],
}
