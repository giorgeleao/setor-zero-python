# -*- coding: utf-8 -*-
"""Fase 352 — Calcular déficit sem valores negativos usando max(0, ...)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "meta": 100, "atual": 120}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina falta(meta, atual) retornando max(0, meta - atual), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "meta": 100, "atual": 72}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame falta(meta, atual) com atual=72 e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 352,
    "titulo": "Déficit Zero",
    "conceito_logica": "Evitar déficit negativo encapsulando max(0, meta - atual) em função",
    "boas_vindas_aria": "Fase 352: falta() devolve 0 quando a meta já foi superada.",
    "missoes": [
        {
            "titulo": "Criar falta(meta, atual) e testar quando atual (120) supera meta (100)",
            "objetivo": "Defina falta(meta, atual) retornando max(0, meta - atual), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar max(0, meta - atual) zera o déficit quando atual já atinge ou passa de meta."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule quanto falta para meta = 100 quando atual = 120."]},
                {"titulo": "Exemplo neutro", "exemplo": "def resto(alvo, feito):\n    return max(0, alvo - feito)\n\nprint(resto(50, 60))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina falta(meta, atual), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Déficit zero validado! Energia atual: {energia}.",
            "dicas": ["Retorne max(0, meta - atual) e chame print(falta(meta, atual))."],
        },
        {
            "titulo": "Testar falta(meta, atual) quando atual (72) fica abaixo de 100",
            "objetivo": "Use print(falta(meta, atual)) para exibir a diferença restante.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando atual é menor que meta, max(0, meta - atual) retorna o saldo pendente."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule quanto falta para meta = 100 quando atual = 72."]},
                {"titulo": "Exemplo neutro", "exemplo": "def resto(alvo, feito):\n    return max(0, alvo - feito)\n\nprint(resto(50, 35))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba falta(meta, atual) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Saldo pendente calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(falta(meta, atual))."],
        },
    ],
}
