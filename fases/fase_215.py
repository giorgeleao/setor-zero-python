# -*- coding: utf-8 -*-
"""Fase 215 — Contar ocorrências de um elemento com .count()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "estados": ["OK", "FALHA", "OK", "OK", "FALHA"],
        "alvo": "OK",
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantas vezes alvo aparece em estados com estados.count(alvo) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "estados": ["OK", "FALHA", "OK", "OK", "FALHA"],
        "alvo": "OK",
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a proporção estados.count(alvo) / len(estados) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 215,
    "titulo": "Contagem Direta",
    "conceito_logica": "Contar ocorrências com .count() e calcular proporção sobre o total",
    "boas_vindas_aria": "Fase 215: lista.count(item) conta quantas vezes o item aparece sem exigir laço manual.",
    "missoes": [
        {
            "titulo": "Contar quantas vezes alvo ('OK') aparece em estados",
            "objetivo": "Use print(estados.count(alvo)) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .count(alvo) retorna o número de vezes que alvo ocorre dentro da lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantas ocorrências de alvo = \"OK\" existem em estados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tags = ["sim", "nao", "sim"]\nprint(tags.count("sim"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba estados.count(alvo) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ocorrências contadas com .count()! Energia atual: {energia}.",
            "dicas": ["Escreva print(estados.count(alvo))."],
        },
        {
            "titulo": "Calcular proporção estados.count(alvo) / len(estados)",
            "objetivo": "Use print(estados.count(alvo) / len(estados)) para exibir a proporção.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir estados.count(alvo) por len(estados) expressa a fração de ocorrências em relação ao total."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a proporção de \"OK\" em estados."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tags = ["sim", "nao", "sim", "sim"]\nprint(tags.count("sim") / len(tags))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba estados.count(alvo) / len(estados) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Proporção calculada com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print(estados.count(alvo) / len(estados))."],
        },
    ],
}
