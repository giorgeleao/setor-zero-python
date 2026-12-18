# -*- coding: utf-8 -*-
"""Fase 384 — Filtrar listas com dupla condição em compreensão."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [15, 65, 85, 98, 72]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [x for x in amostras if 60 <= x <= 90] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "amostras": [15, 65, 85, 98, 72]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len([x for x in amostras if 60 <= x <= 90]) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 384,
    "titulo": "Faixa Nominal",
    "conceito_logica": "Selecionar elementos dentro de intervalo 60 <= x <= 90 com compreensão",
    "boas_vindas_aria": "Fase 384: 60 <= x <= 90 isola apenas as amostras dentro da faixa nominal.",
    "missoes": [
        {
            "titulo": "Filtrar amostras na faixa nominal [60, 90]",
            "objetivo": "Use print([x for x in amostras if 60 <= x <= 90]) para exibir as amostras.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encadear comparações como 60 <= x <= 90 filtra valores dentro de um intervalo fechado."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione os valores de amostras entre 60 e 90 inclusive."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 20, 35, 60]\nprint([x for x in xs if 15 <= x <= 40])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x for x in amostras if 60 <= x <= 90] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Faixa nominal filtrada! Energia atual: {energia}.",
            "dicas": ["Escreva print([x for x in amostras if 60 <= x <= 90])."],
        },
        {
            "titulo": "Contar quantas amostras estão na faixa [60, 90]",
            "objetivo": "Use print(len([x for x in amostras if 60 <= x <= 90])) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre a faixa filtrada mostra quantas leituras ficaram estáveis."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas amostras ficaram entre 60 e 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [5, 20, 35, 60]\nprint(len([x for x in xs if 15 <= x <= 40]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len([x for x in amostras if 60 <= x <= 90]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade na faixa nominal exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len([x for x in amostras if 60 <= x <= 90]))."],
        },
    ],
}
