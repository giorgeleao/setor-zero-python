# -*- coding: utf-8 -*-
"""Fase 345 — Calcular folga ou déficit em relação a uma meta em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [45, 55, 30], "meta": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina folga_meta(xs, meta) retornando sum(xs) - meta, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [45, 55, 30], "meta": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba folga_meta(valores, meta) >= 0 com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 345,
    "titulo": "Folga de Meta",
    "conceito_logica": "Medir sum(xs) - meta em função e verificar superávit",
    "boas_vindas_aria": "Fase 345: folga_meta() mostra quanto sobrou acima da meta ou quanto falta.",
    "missoes": [
        {
            "titulo": "Criar folga_meta(xs, meta) e aplicar em valores (130) e meta (100)",
            "objetivo": "Defina folga_meta(xs, meta) retornando sum(xs) - meta, chame com valores, meta e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Subtrair meta de sum(xs) indica folga positiva quando supera o alvo e déficit quando fica abaixo."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a folga de valores = [45, 55, 30] frente a meta = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "def saldo(ns, alvo):\n    return sum(ns) - alvo\n\nprint(saldo([30, 40], 50))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina folga_meta(xs, meta), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Folga de meta calculada! Energia atual: {energia}.",
            "dicas": ["Retorne sum(xs) - meta e chame print(folga_meta(valores, meta))."],
        },
        {
            "titulo": "Verificar se folga_meta(valores, meta) >= 0",
            "objetivo": "Use print(folga_meta(valores, meta) >= 0) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar folga_meta() com 0 confirma se o lote cumpriu ou superou a meta."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se há superávit em relação à meta."]},
                {"titulo": "Exemplo neutro", "exemplo": "def saldo(ns, alvo):\n    return sum(ns) - alvo\n\nprint(saldo([30, 40], 50) >= 0)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba folga_meta(valores, meta) >= 0 usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Superávit verificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(folga_meta(valores, meta) >= 0)."],
        },
    ],
}
