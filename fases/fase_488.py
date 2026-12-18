# -*- coding: utf-8 -*-
"""Fase 488 — Limitar valor ao intervalo [lo, hi] com clamp em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 135, "lo": 0, "hi": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina clamp(v, lo, hi) retornando max(lo, min(v, hi)), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valor": -15, "lo": 0, "hi": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame clamp(valor, lo, hi) com valor = -15 e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 488,
    "titulo": "Saturação Segura",
    "conceito_logica": "Aplicar clamp com max(lo, min(v, hi)) dentro de função",
    "boas_vindas_aria": "Fase 488: clamp() impede que leituras extremas estourem os limites do painel.",
    "missoes": [
        {
            "titulo": "Criar clamp(v, lo, hi) e limitar valor = 135 em [0, 100]",
            "objetivo": "Defina clamp(v, lo, hi) retornando max(lo, min(v, hi)), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar min(v, hi) e max(lo, ...) fixa qualquer número dentro de [lo, hi]."]},
                {"titulo": "História e contexto", "paragrafos": ["Sature valor = 135 para caber em [0, 100]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def clamp(x, a, b):\n    return max(a, min(x, b))\n\nprint(clamp(120, 0, 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina clamp(v, lo, hi), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Limite superior aplicado! Energia atual: {energia}.",
            "dicas": ["Retorne max(lo, min(v, hi)) e chame print(clamp(valor, lo, hi))."],
        },
        {
            "titulo": "Testar clamp(valor, lo, hi) com valor = -15",
            "objetivo": "Use print(clamp(valor, lo, hi)) para exibir 0.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Valores abaixo de lo são elevados até o piso do intervalo."]},
                {"titulo": "História e contexto", "paragrafos": ["Sature valor = -15 para [0, 100]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def clamp(x, a, b):\n    return max(a, min(x, b))\n\nprint(clamp(-5, 0, 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba clamp(valor, lo, hi) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Limite inferior aplicado! Energia atual: {energia}.",
            "dicas": ["Escreva print(clamp(valor, lo, hi))."],
        },
    ],
}
