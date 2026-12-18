# -*- coding: utf-8 -*-
"""Fase 267 — Calcular mínimo e máximo apenas sobre valores filtrados."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [0, 45, 0, 80, 30]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre [a for a in amostras if a > 0] e exiba min(validas) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [0, 45, 0, 80, 30]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre [a for a in amostras if a > 0] e exiba max(validas) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 267,
    "titulo": "Extremos Válidos",
    "conceito_logica": "Descartar zeros com filtro antes de calcular min() e max()",
    "boas_vindas_aria": "Fase 267: remover leituras zeradas antes de chamar min() evita distorcer o piso.",
    "missoes": [
        {
            "titulo": "Encontrar o menor valor positivo (a > 0) em amostras",
            "objetivo": "Monte validas = [a for a in amostras if a > 0] e exiba print(min(validas)).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar a > 0 remove zeros antes de chamar min(), revelando o menor valor válido."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra o menor valor positivo em amostras = [0, 45, 0, 80, 30]."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [0, 12, 0, 25]\noks = [x for x in xs if x > 0]\nprint(min(oks))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte validas com a > 0 e imprima min(validas) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Menor valor positivo encontrado! Energia atual: {energia}.",
            "dicas": ["Faça validas = [a for a in amostras if a > 0] e chame print(min(validas))."],
        },
        {
            "titulo": "Encontrar o maior valor positivo (a > 0) em amostras",
            "objetivo": "Monte validas = [a for a in amostras if a > 0] e exiba print(max(validas)).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar max(validas) sobre a lista filtrada retorna o pico entre os valores positivos."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra o maior valor positivo em amostras."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [0, 12, 0, 25]\noks = [x for x in xs if x > 0]\nprint(max(oks))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Monte validas com a > 0 e imprima max(validas) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Maior valor positivo encontrado! Energia atual: {energia}.",
            "dicas": ["Faça validas = [a for a in amostras if a > 0] e chame print(max(validas))."],
        },
    ],
}
