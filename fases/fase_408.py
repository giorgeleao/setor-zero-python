# -*- coding: utf-8 -*-
"""Fase 408 — Calcular desvio absoluto entre leituras com abs() em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "alvo": 100, "medido": 84}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina desvio(a, b) retornando abs(a - b), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "alvo": 100, "medido": 84, "tolerancia": 20}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba desvio(alvo, medido) <= tolerancia com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 408,
    "titulo": "Desvio Tolerável",
    "conceito_logica": "Medir distância sem sinal com abs() e comparar contra tolerância",
    "boas_vindas_aria": "Fase 408: desvio() avalia a distância do sensor ao alvo independentemente do sinal.",
    "missoes": [
        {
            "titulo": "Criar desvio(a, b) e calcular entre alvo (100) e medido (84)",
            "objetivo": "Defina desvio(a, b) retornando abs(a - b), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função abs(a - b) devolve a distância não negativa entre dois valores."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o desvio absoluto entre alvo = 100 e medido = 84."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dist(x, y):\n    return abs(x - y)\n\nprint(dist(10, 18))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina desvio(a, b), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Desvio absoluto calculado! Energia atual: {energia}.",
            "dicas": ["Retorne abs(a - b) e chame print(desvio(alvo, medido))."],
        },
        {
            "titulo": "Verificar se desvio(alvo, medido) <= tolerancia (20)",
            "objetivo": "Use print(desvio(alvo, medido) <= tolerancia) para exibir True ou False.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar desvio() com tolerancia confirma se a leitura é aceitável."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se o desvio está dentro de tolerancia = 20."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dist(x, y):\n    return abs(x - y)\n\nprint(dist(10, 18) <= 10)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba desvio(alvo, medido) <= tolerancia usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tolerância verificada! Energia atual: {energia}.",
            "dicas": ["Escreva print(desvio(alvo, medido) <= tolerancia)."],
        },
    ],
}
