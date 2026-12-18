# -*- coding: utf-8 -*-
"""Fase 338 — Calcular média apenas de valores positivos em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [-10, 40, 0, 60, -5]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina media_pos(xs) com pos = [x for x in xs if x > 0], chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [-10, 40, 0, 60, -5]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [x for x in amostras if x > 0] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 338,
    "titulo": "Média Positiva",
    "conceito_logica": "Filtrar valores > 0 antes de calcular média dentro de função",
    "boas_vindas_aria": "Fase 338: media_pos() ignora zeros e leituras negativas antes de dividir.",
    "missoes": [
        {
            "titulo": "Criar media_pos(xs) e calcular média dos positivos de amostras",
            "objetivo": "Defina media_pos(xs) com pos = [x for x in xs if x > 0] retornando sum(pos) / len(pos); chame com amostras e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Filtrar x > 0 antes de dividir por len(pos) evita que zeros ou negativos distorçam a média."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média dos valores positivos de amostras = [-10, 40, 0, 60, -5]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def med_ok(vs):\n    p = [v for v in vs if v > 0]\n    return sum(p) / len(p)\n\nprint(med_ok([-2, 10, 20]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina media_pos(xs), chame com amostras e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média positiva calculada! Energia atual: {energia}.",
            "dicas": ["Faça pos = [x for x in xs if x > 0], retorne sum(pos) / len(pos) e chame print(media_pos(amostras))."],
        },
        {
            "titulo": "Exibir os valores positivos filtrados de amostras",
            "objetivo": "Use print([x for x in amostras if x > 0]) para exibir os positivos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Inspecionar [x for x in amostras if x > 0] confirma quais leituras entraram na média."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste os valores maiores que zero em amostras."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [-2, 10, 20]\nprint([x for x in xs if x > 0])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x for x in amostras if x > 0] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valores positivos exibidos! Energia atual: {energia}.",
            "dicas": ["Escreva print([x for x in amostras if x > 0])."],
        },
    ],
}
