# -*- coding: utf-8 -*-
"""Fase 387 — Ordenar identificadores por comprimento com key=len."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "rotulos": ["TELEMETRIA", "IO", "SYNC"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(rotulos, key=len) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "rotulos": ["TELEMETRIA", "IO", "SYNC"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(rotulos, key=len) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 387,
    "titulo": "Largura de Rótulo",
    "conceito_logica": "Ordenar e localizar maior texto por comprimento usando key=len",
    "boas_vindas_aria": "Fase 387: key=len organiza rótulos do mais curto ao mais longo.",
    "missoes": [
        {
            "titulo": "Ordenar rotulos do menor para o maior comprimento com key=len",
            "objetivo": "Use print(sorted(rotulos, key=len)) para exibir a lista ordenada.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar key=len para sorted() ordena strings pelo número de caracteres."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene rotulos = [\"TELEMETRIA\", \"IO\", \"SYNC\"] por tamanho."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["ABC", "X", "DE"]\nprint(sorted(xs, key=len))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(rotulos, key=len) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rótulos ordenados por tamanho! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rotulos, key=len))."],
        },
        {
            "titulo": "Exibir o rótulo mais longo usando max(rotulos, key=len)",
            "objetivo": "Use print(max(rotulos, key=len)) para exibir o rótulo mais longo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função max(rotulos, key=len) devolve a string com maior comprimento."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra qual rótulo ocupa mais espaço na tela."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["ABC", "X", "DE"]\nprint(max(xs, key=len))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(rotulos, key=len) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Rótulo mais longo identificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(rotulos, key=len))."],
        },
    ],
}
