# -*- coding: utf-8 -*-
"""Fase 412 — Calcular médias de pares adjacentes com zip() em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "serie": [10, 20, 40, 60]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_par(xs) retornando [(a + b) / 2 for a, b in zip(xs, xs[1:])], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "serie": [10, 20, 40, 60]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(media_par(serie)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 412,
    "titulo": "Suavização Local",
    "conceito_logica": "Calcular médias de elementos vizinhos com zip(xs, xs[1:])",
    "boas_vindas_aria": "Fase 412: media_par() suaviza oscilações rápidas entre amostras consecutivas.",
    "missoes": [
        {
            "titulo": "Criar media_par(xs) e suavizar serie",
            "objetivo": "Defina media_par(xs) retornando [(a + b) / 2 for a, b in zip(xs, xs[1:])], chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Parear xs com xs[1:] em zip() permite calcular a média de cada par vizinho."]},
                {"titulo": "História e contexto", "paragrafos": ["Suavize serie = [10, 20, 40, 60] calculando médias de pares."]},
                {"titulo": "Exemplo neutro", "exemplo": "def mpar(vs):\n    return [(a + b) / 2 for a, b in zip(vs, vs[1:])]\n\nprint(mpar([2, 6, 10]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_par(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Série suavizada! Energia atual: {energia}.",
            "dicas": ["Retorne [(a + b) / 2 for a, b in zip(xs, xs[1:])] e chame print(media_par(serie))."],
        },
        {
            "titulo": "Contar quantos pares suavizados foram gerados",
            "objetivo": "Use print(len(media_par(serie))) para exibir a quantidade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma janela de 2 elementos sobre N amostras gera N - 1 médias."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas médias de pares existem em media_par(serie)."]},
                {"titulo": "Exemplo neutro", "exemplo": "def mpar(vs):\n    return [(a + b) / 2 for a, b in zip(vs, vs[1:])]\n\nprint(len(mpar([2, 6, 10])))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(media_par(serie)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de pares conferida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(media_par(serie)))."],
        },
    ],
}
