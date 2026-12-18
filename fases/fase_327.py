# -*- coding: utf-8 -*-
"""Fase 327 — Ordenar códigos por tamanho com key=len."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "rotulos": ["SETOR-07", "A", "NODO-B", "XY"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene rotulos por tamanho com sorted(rotulos, key=len) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "rotulos": ["SETOR-07", "A", "NODO-B", "XY"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba o maior rótulo com max(rotulos, key=len) usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 327,
    "titulo": "Ordenação por Tamanho",
    "conceito_logica": "Ordenar e selecionar strings por comprimento usando key=len",
    "boas_vindas_aria": "Fase 327: key=len organiza rótulos do mais curto ao mais longo sem escrever lambda.",
    "missoes": [
        {
            "titulo": "Ordenar rotulos do menor para o maior tamanho com key=len",
            "objetivo": "Use print(sorted(rotulos, key=len)) para exibir os rótulos ordenados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar key=len para sorted() usa o comprimento de cada string como critério de ordenação."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene rotulos = [\"SETOR-07\", \"A\", \"NODO-B\", \"XY\"] por tamanho."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["bbb", "a", "cc"]\nprint(sorted(xs, key=len))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(rotulos, key=len) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Rótulos ordenados por tamanho! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(rotulos, key=len))."],
        },
        {
            "titulo": "Exibir o rótulo mais longo com max(rotulos, key=len)",
            "objetivo": "Use print(max(rotulos, key=len)) para exibir o maior rótulo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função max(rotulos, key=len) seleciona a string com maior quantidade de caracteres."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o rótulo mais longo de rotulos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["bbb", "a", "cc"]\nprint(max(xs, key=len))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(rotulos, key=len) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Rótulo mais longo exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(rotulos, key=len))."],
        },
    ],
}
