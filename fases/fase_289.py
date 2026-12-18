# -*- coding: utf-8 -*-
"""Fase 289 — Encontrar o índice do maior valor com enumerate() e max()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [12, 84, 53, 91, 40]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(enumerate(sinais), key=lambda p: p[1])[0] com print() para mostrar o índice do máximo."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": [12, 84, 53, 91, 40]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(enumerate(sinais), key=lambda p: p[1]) com print() para mostrar (índice, valor)."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 289,
    "titulo": "Índice do Pico",
    "conceito_logica": "Descobrir posição e valor do máximo combinando enumerate() e max(..., key=...)",
    "boas_vindas_aria": "Fase 289: max(enumerate(sinais), key=lambda p: p[1]) localiza o pico e sua posição de uma só vez.",
    "missoes": [
        {
            "titulo": "Encontrar o índice do maior sinal com enumerate() e max()",
            "objetivo": "Use print(max(enumerate(sinais), key=lambda p: p[1])[0]) para exibir o índice.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["enumerate(sinais) gera pares (idx, val); max(..., key=lambda p: p[1])[0] retorna o índice do maior valor."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra em sinais = [12, 84, 53, 91, 40] o índice onde ocorre o pico."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [7, 25, 14]\nprint(max(enumerate(xs), key=lambda p: p[1])[0])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(enumerate(sinais), key=lambda p: p[1])[0] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Índice do pico localizado! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(enumerate(sinais), key=lambda p: p[1])[0])."],
        },
        {
            "titulo": "Exibir o par (índice, valor) do maior sinal",
            "objetivo": "Use print(max(enumerate(sinais), key=lambda p: p[1])) para exibir a tupla.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Sem o [0] final, max(enumerate(sinais), key=lambda p: p[1]) devolve a tupla completa (idx, val)."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre o par (índice, valor) correspondente ao maior sinal."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [7, 25, 14]\nprint(max(enumerate(xs), key=lambda p: p[1]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(enumerate(sinais), key=lambda p: p[1]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Par de pico exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(enumerate(sinais), key=lambda p: p[1]))."],
        },
    ],
}
