# -*- coding: utf-8 -*-
"""Fase 465 — Calcular médias de janelas de tamanho 2 em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "serie": [10, 20, 40, 60]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_janela2(xs) retornando [(xs[i]+xs[i+1])/2 for i in range(len(xs)-1)], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "serie": [10, 20, 40, 60]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(media_janela2(serie)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 465,
    "titulo": "Janela Deslizante",
    "conceito_logica": "Calcular médias consecutivas de pares adjacentes em função",
    "boas_vindas_aria": "Fase 465: media_janela2() suaviza oscilações entre leituras vizinhas.",
    "missoes": [
        {
            "titulo": "Criar media_janela2(xs) e suavizar serie",
            "objetivo": "Defina media_janela2(xs) retornando [(xs[i] + xs[i + 1]) / 2 for i in range(len(xs) - 1)], chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Iterar até len(xs) - 1 permite acessar cada par adjacente (xs[i], xs[i + 1])."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média de cada par consecutivo em serie = [10, 20, 40, 60]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def j2(vs):\n    return [(vs[i] + vs[i + 1]) / 2 for i in range(len(vs) - 1)]\n\nprint(j2([2, 6, 10]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_janela2(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Janela deslizante calculada! Energia atual: {energia}.",
            "dicas": ["Retorne [(xs[i] + xs[i + 1]) / 2 for i in range(len(xs) - 1)] e chame print(media_janela2(serie))."],
        },
        {
            "titulo": "Exibir quantas janelas foram geradas",
            "objetivo": "Use print(len(media_janela2(serie))) para exibir o tamanho da saída.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma janela de 2 elementos sobre N amostras produz N - 1 médias."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas médias existem em media_janela2(serie)."]},
                {"titulo": "Exemplo neutro", "exemplo": "def j2(vs):\n    return [(vs[i] + vs[i + 1]) / 2 for i in range(len(vs) - 1)]\n\nprint(len(j2([2, 6, 10])))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(media_janela2(serie)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de janelas exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(media_janela2(serie)))."],
        },
    ],
}
