# -*- coding: utf-8 -*-
"""Fase 455 — Calcular desvio absoluto entre meta e leitura em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "meta": 100, "leitura": 86}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina desvio(a, b) retornando abs(a - b), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "meta": 100, "leitura": 86, "tolerancia": 15}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba desvio(meta, leitura) <= tolerancia com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 455,
    "titulo": "Desvio Absoluto",
    "conceito_logica": "Medir distância sem sinal com abs(a - b) em função",
    "boas_vindas_aria": "Fase 455: desvio() avalia o afastamento em relação à meta sem depender do sinal.",
    "missoes": [
        {
            "titulo": "Criar desvio(a, b) e medir distância entre 100 e 86",
            "objetivo": "Defina desvio(a, b) retornando abs(a - b), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função abs() retorna a magnitude positiva da diferença entre dois valores."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o desvio absoluto entre meta = 100 e leitura = 86."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dist(x, y):\n    return abs(x - y)\n\nprint(dist(50, 57))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina desvio(a, b), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Desvio absoluto calculado! Energia atual: {energia}.",
            "dicas": ["Retorne abs(a - b) e chame print(desvio(meta, leitura))."],
        },
        {
            "titulo": "Verificar se o desvio está dentro da tolerância (15)",
            "objetivo": "Use print(desvio(meta, leitura) <= tolerancia) para exibir True.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Comparar o desvio com tolerancia define se a leitura é aceitável."]},
                {"titulo": "História e contexto", "paragrafos": ["Confirme se desvio(meta, leitura) <= tolerancia."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dist(x, y):\n    return abs(x - y)\n\nprint(dist(50, 57) <= 10)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba desvio(meta, leitura) <= tolerancia usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Tolerância validada! Energia atual: {energia}.",
            "dicas": ["Escreva print(desvio(meta, leitura) <= tolerancia)."],
        },
    ],
}
