# -*- coding: utf-8 -*-
"""Fase 428 — Limitar valor em faixa [lo, hi] com função clamp."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 140, "lo": 0, "hi": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina clamp(v, lo, hi) retornando max(lo, min(hi, v)), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valor": -12, "lo": 0, "hi": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame clamp(valor, lo, hi) com valor negativo (-12) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 428,
    "titulo": "Saturação Segura",
    "conceito_logica": "Aplicar max(lo, min(hi, v)) em função para saturar leituras",
    "boas_vindas_aria": "Fase 428: clamp() impede que picos ou quedas ultrapassem os limites do painel.",
    "missoes": [
        {
            "titulo": "Criar clamp(v, lo, hi) e saturar valor acima do teto (140)",
            "objetivo": "Defina clamp(v, lo, hi) retornando max(lo, min(hi, v)), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A composição max(lo, min(hi, v)) prende v dentro do intervalo [lo, hi]."]},
                {"titulo": "História e contexto", "paragrafos": ["Sature valor = 140 entre lo = 0 e hi = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "def lim(x, a, b):\n    return max(a, min(b, x))\n\nprint(lim(50, 0, 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina clamp(v, lo, hi), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Saturação superior aplicada! Energia atual: {energia}.",
            "dicas": ["Retorne max(lo, min(hi, v)) e chame print(clamp(valor, lo, hi))."],
        },
        {
            "titulo": "Testar clamp(valor, lo, hi) com valor abaixo do piso (-12)",
            "objetivo": "Use print(clamp(valor, lo, hi)) para exibir 0.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando v fica abaixo de lo, max(lo, ...) devolve o piso definido."]},
                {"titulo": "História e contexto", "paragrafos": ["Sature valor = -12 entre lo = 0 e hi = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "def lim(x, a, b):\n    return max(a, min(b, x))\n\nprint(lim(-5, 0, 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba clamp(valor, lo, hi) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Saturação inferior aplicada! Energia atual: {energia}.",
            "dicas": ["Escreva print(clamp(valor, lo, hi))."],
        },
    ],
}
