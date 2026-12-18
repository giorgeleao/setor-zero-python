# -*- coding: utf-8 -*-
"""Fase 332 — Calcular variação absoluta entre dois ciclos em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "anterior": 80, "atual": 104}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina variacao(ant, atu) retornando atu - ant, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "anterior": 80, "atual": 104}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba variacao(anterior, atual) > 0 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 332,
    "titulo": "Delta de Ciclo",
    "conceito_logica": "Calcular variação atu - ant em função e testar crescimento",
    "boas_vindas_aria": "Fase 332: variacao(ant, atu) mostra se o ciclo subiu ou caiu em relação ao anterior.",
    "missoes": [
        {
            "titulo": "Criar variacao(ant, atu) e calcular delta de anterior (80) para atual (104)",
            "objetivo": "Defina variacao(ant, atu) retornando atu - ant, chame com anterior, atual e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Calcular atu - ant preserva o sinal da mudança: positivo indica alta e negativo indica queda."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a variação entre anterior = 80 e atual = 104."]},
                {"titulo": "Exemplo neutro", "exemplo": "def delta(a, b):\n    return b - a\n\nprint(delta(40, 55))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina variacao(ant, atu), chame com anterior, atual e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Variação de ciclo calculada! Energia atual: {energia}.",
            "dicas": ["Retorne atu - ant e chame print(variacao(anterior, atual))."],
        },
        {
            "titulo": "Verificar se variacao(anterior, atual) > 0",
            "objetivo": "Use print(variacao(anterior, atual) > 0) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Testar variacao(anterior, atual) > 0 confirma se houve avanço no ciclo."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se o ciclo atual superou o anterior."]},
                {"titulo": "Exemplo neutro", "exemplo": "def delta(a, b):\n    return b - a\n\nprint(delta(40, 55) > 0)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba variacao(anterior, atual) > 0 usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Crescimento verificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(variacao(anterior, atual) > 0)."],
        },
    ],
}
