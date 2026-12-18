# -*- coding: utf-8 -*-
"""Fase 221 — Filtrar índices com enumerate() sob condição."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [15, 80, 30, 95, 20],
        "corte": 75,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [idx for idx, val in enumerate(leituras) if val >= corte] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [15, 80, 30, 95, 20],
        "corte": 75,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [(idx, val) for idx, val in enumerate(leituras) if val >= corte] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 221,
    "titulo": "Índices em Alerta",
    "conceito_logica": "Localizar posições e pares (índice, valor) que atendem a um limiar com enumerate()",
    "boas_vindas_aria": "Fase 221: enumerate() com condição no final revela exatamente onde ocorreram os picos na lista.",
    "missoes": [
        {
            "titulo": "Listar índices de leituras com valor >= corte (75)",
            "objetivo": "Use print([idx for idx, val in enumerate(leituras) if val >= corte]) para exibir os índices.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Colocar if val >= corte ao final da compreensão com enumerate(leituras) seleciona apenas os índices das leituras altas."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra os índices em leituras = [15, 80, 30, 95, 20] cujo valor é >= corte = 75."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 50, 20, 60]\nprint([i for i, v in enumerate(xs) if v >= 50])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [idx for idx, val in enumerate(leituras) if val >= corte] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Índices em alerta localizados! Energia atual: {energia}.",
            "dicas": ["Escreva print([idx for idx, val in enumerate(leituras) if val >= corte])."],
        },
        {
            "titulo": "Listar pares (idx, val) de leituras com valor >= corte (75)",
            "objetivo": "Use print([(idx, val) for idx, val in enumerate(leituras) if val >= corte]) para exibir os pares.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar (idx, val) na compreensão mantém tanto a posição quanto o valor que disparou o filtro."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os pares (idx, val) de leituras que estão com val >= 75."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [10, 50, 20, 60]\nprint([(i, v) for i, v in enumerate(xs) if v >= 50])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [(idx, val) for idx, val in enumerate(leituras) if val >= corte] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pares de índice e valor exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([(idx, val) for idx, val in enumerate(leituras) if val >= corte])."],
        },
    ],
}
