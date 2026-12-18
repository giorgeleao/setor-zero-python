# -*- coding: utf-8 -*-
"""Fase 375 — Restringir valores a intervalo [lo, hi] com clamp em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 130, "lo": 0, "hi": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina clamp(v, lo, hi) retornando max(lo, min(v, hi)), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [-15, 45, 120], "lo": 0, "hi": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [clamp(v, lo, hi) for v in valores] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 375,
    "titulo": "Clamp de Sinal",
    "conceito_logica": "Encapsular max(lo, min(v, hi)) em função para limitar valores em ambos os lados",
    "boas_vindas_aria": "Fase 375: clamp() impede que o sinal ultrapasse o piso ou o teto.",
    "missoes": [
        {
            "titulo": "Criar clamp(v, lo, hi) e limitar valor (130) a [0, 100]",
            "objetivo": "Defina clamp(v, lo, hi) retornando max(lo, min(v, hi)), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar max(lo, min(v, hi)) prende v dentro do intervalo fechado [lo, hi]."]},
                {"titulo": "História e contexto", "paragrafos": ["Restrinja valor = 130 ao intervalo [0, 100]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def limitar(x, a, b):\n    return max(a, min(x, b))\n\nprint(limitar(95, 0, 50))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina clamp(v, lo, hi), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Clamp aplicado com sucesso! Energia atual: {energia}.",
            "dicas": ["Retorne max(lo, min(v, hi)) e chame print(clamp(valor, lo, hi))."],
        },
        {
            "titulo": "Aplicar clamp(v, lo, hi) em todos os valores da lista",
            "objetivo": "Use print([clamp(v, lo, hi) for v in valores]) para exibir os valores ajustados.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Reutilizar clamp() na compreensão normaliza negativos e excessos de uma só vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Ajuste valores = [-15, 45, 120] para [0, 100]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def limitar(x, a, b):\n    return max(a, min(x, b))\n\nxs = [-5, 25, 80]\nprint([limitar(x, 0, 50) for x in xs])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [clamp(v, lo, hi) for v in valores] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista ajustada por clamp! Energia atual: {energia}.",
            "dicas": ["Escreva print([clamp(v, lo, hi) for v in valores])."],
        },
    ],
}
