# -*- coding: utf-8 -*-
"""Fase 468 — Validar intervalo fechado [lo, hi] em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 75, "lo": 50, "hi": 100}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina na_faixa(v, lo, hi) retornando lo <= v <= hi, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valor": 120, "lo": 50, "hi": 100}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame na_faixa(valor, lo, hi) com valor fora da faixa (120) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 468,
    "titulo": "Guarda de Faixa",
    "conceito_logica": "Usar comparação encadeada lo <= v <= hi dentro de função",
    "boas_vindas_aria": "Fase 468: na_faixa() confirma se a leitura está dentro do intervalo nominal.",
    "missoes": [
        {
            "titulo": "Criar na_faixa(v, lo, hi) e testar valor = 75",
            "objetivo": "Defina na_faixa(v, lo, hi) retornando lo <= v <= hi, chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparações encadeadas como lo <= v <= hi deixam a validação legível."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se valor = 75 está entre lo = 50 e hi = 100."]},
                {"titulo": "Exemplo neutro", "exemplo": "def entre(x, a, b):\n    return a <= x <= b\n\nprint(entre(15, 10, 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina na_faixa(v, lo, hi), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Faixa nominal validada! Energia atual: {energia}.",
            "dicas": ["Retorne lo <= v <= hi e chame print(na_faixa(valor, lo, hi))."],
        },
        {
            "titulo": "Testar na_faixa(valor, lo, hi) com valor = 120",
            "objetivo": "Use print(na_faixa(valor, lo, hi)) para exibir False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Valores acima de hi retornam False na guarda de intervalo."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme que valor = 120 fica fora de [50, 100]."]},
                {"titulo": "Exemplo neutro", "exemplo": "def entre(x, a, b):\n    return a <= x <= b\n\nprint(entre(25, 10, 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba na_faixa(valor, lo, hi) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Excesso detectado! Energia atual: {energia}.",
            "dicas": ["Escreva print(na_faixa(valor, lo, hi))."],
        },
    ],
}
