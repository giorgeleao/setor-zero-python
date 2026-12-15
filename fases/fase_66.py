# -*- coding: utf-8 -*-
"""Fase 66 — Gerar sequências numéricas com range(inicio, fim, passo)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Use um laço for com range(0, 10, 2) (ou similar) e exiba os valores com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Use range() com passo negativo (ex.: range(10, 0, -2)) em um for e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 66,
    "titulo": "Gerador de Pulsos",
    "conceito_logica": "Controlar início, limite e passo em range(inicio, fim, passo)",
    "boas_vindas_aria": "Fase 66: range() aceita três argumentos para gerar pulsos crescentes ou decrescentes.",
    "missoes": [
        {
            "titulo": "Gerar pulsos pares com range(0, 10, 2)",
            "objetivo": "Use for i in range(0, 10, 2): e imprima cada valor com print(i).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com range(inicio, fim, passo), o laço começa em inicio, avança de passo em passo e para antes de fim."]},
                {"titulo": "História e contexto", "paragrafos": ["Gere pulsos de sincronia de 0 até 8 avançando de 2 em 2."]},
                {"titulo": "Exemplo neutro", "exemplo": "for x in range(1, 7, 2):\n    print(x)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use range(0, 10, 2) em um for e exiba os valores com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Pulsos crescentes gerados! Energia atual: {energia}.",
            "dicas": ["Lembre que o valor final (10) não é incluído no range."],
        },
        {
            "titulo": "Gerar pulsos decrescentes com passo negativo",
            "objetivo": "Use for i in range(10, 0, -2): e exiba cada número com print(i).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Um passo negativo faz range() contar para trás, do início até antes do fim."]},
                {"titulo": "História e contexto", "paragrafos": ["Emita uma sequência decrescente de 10 até 2 diminuindo de 2 em 2."]},
                {"titulo": "Exemplo neutro", "exemplo": "for n in range(6, 0, -2):\n    print(n)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use range(10, 0, -2) em um for e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Pulsos decrescentes concluídos! Energia atual: {energia}.",
            "dicas": ["Use -2 como terceiro argumento do range()."],
        },
    ],
}