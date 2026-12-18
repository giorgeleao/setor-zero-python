# -*- coding: utf-8 -*-
"""Fase 244 — Criar funções que calculam diferença ou razão entre dois indicadores."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "atual": 120, "anterior": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina variacao(atual, ant) retornando atual - ant, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "atual": 120, "anterior": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina razao(atual, ant) retornando atual / ant, chame e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 244,
    "titulo": "Indicador Comparativo",
    "conceito_logica": "Calcular variação absoluta e razão entre dois valores por meio de funções",
    "boas_vindas_aria": "Fase 244: comparar atual com anterior em funções facilita acompanhar evolução de métricas.",
    "missoes": [
        {
            "titulo": "Criar variacao(atual, ant) retornando atual - ant",
            "objetivo": "Defina variacao(atual, ant) retornando atual - ant, chame com atual e anterior e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Subtrair ant de atual dentro de variacao(atual, ant) mede o ganho ou queda do indicador."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a variação entre atual = 120 e anterior = 100 usando função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def delta(novo, velho):\n    return novo - velho\n\nprint(delta(50, 40))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina variacao(atual, ant), chame com atual e anterior e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Variação calculada por função! Energia atual: {energia}.",
            "dicas": ["Retorne atual - ant e chame print(variacao(atual, anterior))."],
        },
        {
            "titulo": "Criar razao(atual, ant) retornando atual / ant",
            "objetivo": "Defina razao(atual, ant) retornando atual / ant, chame com atual e anterior e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir atual por ant calcula a razão multiplicativa entre o valor atual e o anterior."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a razão entre atual = 120 e anterior = 100 usando função."]},
                {"titulo": "Exemplo neutro", "exemplo": "def fator(novo, velho):\n    return novo / velho\n\nprint(fator(50, 40))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina razao(atual, ant), chame com atual e anterior e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Razão entre indicadores calculada! Energia atual: {energia}.",
            "dicas": ["Retorne atual / ant e chame print(razao(atual, anterior))."],
        },
    ],
}
