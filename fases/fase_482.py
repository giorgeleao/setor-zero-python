# -*- coding: utf-8 -*-
"""Fase 482 — Calcular média truncada em 1 casa decimal em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [88, 91, 94]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_1casa(xs) retornando round(sum(xs) / len(xs), 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [88, 91, 94]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(leituras) - min(leituras) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 482,
    "titulo": "Amplitude e Média",
    "conceito_logica": "Calcular média arredondada e amplitude max - min",
    "boas_vindas_aria": "Fase 482: media_1casa() e a amplitude resumem a estabilidade do canal.",
    "missoes": [
        {
            "titulo": "Criar media_1casa(xs) e calcular sobre leituras",
            "objetivo": "Defina media_1casa(xs) retornando round(sum(xs) / len(xs), 1), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir sum(xs) por len(xs) e arredondar com round(..., 1) padroniza relatórios."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média de leituras = [88, 91, 94]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def m1(vs):\n    return round(sum(vs) / len(vs), 1)\n\nprint(m1([10, 20, 31]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_1casa(xs), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média calculada! Energia atual: {energia}.",
            "dicas": ["Retorne round(sum(xs) / len(xs), 1) e chame print(media_1casa(leituras))."],
        },
        {
            "titulo": "Exibir a amplitude com max(leituras) - min(leituras)",
            "objetivo": "Use print(max(leituras) - min(leituras)) para exibir a amplitude.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A diferença entre máximo e mínimo mede a dispersão do lote."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a amplitude de leituras."]},
                {"titulo": "Exemplo neutro", "exemplo": "vs = [10, 20, 31]\nprint(max(vs) - min(vs))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(leituras) - min(leituras) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Amplitude exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(leituras) - min(leituras))."],
        },
    ],
}
