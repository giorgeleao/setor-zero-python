# -*- coding: utf-8 -*-
"""Fase 263 — Encapsular verificação de intervalo em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 72, "lo": 50, "hi": 90}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina na_faixa(x, lo, hi) retornando lo <= x <= hi, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [30, 60, 85, 110], "lo": 50, "hi": 90}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre [x for x in leituras if na_faixa(x, lo, hi)] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 263,
    "titulo": "Validador de Faixa",
    "conceito_logica": "Criar função de intervalo (lo <= x <= hi) e reutilizá-la em filtros",
    "boas_vindas_aria": "Fase 263: na_faixa(x, lo, hi) centraliza a regra de intervalo para valores isolados e listas.",
    "missoes": [
        {
            "titulo": "Criar na_faixa(x, lo, hi) e testar valor (72) entre 50 e 90",
            "objetivo": "Defina na_faixa(x, lo, hi) retornando lo <= x <= hi, chame com valor, lo, hi e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A comparação encadeada lo <= x <= hi verifica se x pertence ao intervalo fechado."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se valor = 72 está entre lo = 50 e hi = 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dentro(n, a, b):\n    return a <= n <= b\n\nprint(dentro(15, 10, 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina na_faixa(x, lo, hi), chame com valor, lo, hi e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Faixa validada pela função! Energia atual: {energia}.",
            "dicas": ["Retorne lo <= x <= hi e chame print(na_faixa(valor, lo, hi))."],
        },
        {
            "titulo": "Filtrar leituras dentro de [lo, hi] usando na_faixa()",
            "objetivo": "Use print([x for x in leituras if na_faixa(x, lo, hi)]) para exibir os valores válidos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Reutilizar na_faixa(x, lo, hi) na compreensão filtra toda a lista com a mesma regra."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de leituras = [30, 60, 85, 110] os valores entre 50 e 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dentro(n, a, b):\n    return a <= n <= b\n\nxs = [5, 12, 25]\nprint([x for x in xs if dentro(x, 10, 20)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [x for x in leituras if na_faixa(x, lo, hi)] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Leituras filtradas pela função de faixa! Energia atual: {energia}.",
            "dicas": ["Escreva print([x for x in leituras if na_faixa(x, lo, hi)])."],
        },
    ],
}
