# -*- coding: utf-8 -*-
"""Fase 131 — Gerar sequências numéricas regressivas e com passo usando range()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "inicio": 10, "fim": 0, "passo": -2}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use list(range(inicio, fim, passo)) (ou um laço for com range) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "n": 5}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 3:
        return "Use um laço for com range(n, 0, -1) para exibir contagem regressiva com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 131,
    "titulo": "Contagem Inversa",
    "conceito_logica": "Usar passo negativo em range(inicio, fim, passo) para sequências decrescentes",
    "boas_vindas_aria": "Fase 131: com passo negativo, range() desce do maior para o menor até parar antes do limite final.",
    "missoes": [
        {
            "titulo": "Gerar lista decrescente com range(inicio, fim, passo)",
            "objetivo": "Use print(list(range(inicio, fim, passo))) para exibir a sequência decrescente.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em range(inicio, fim, passo), um passo negativo faz a contagem decrescer até antes de fim."]},
                {"titulo": "História e contexto", "paragrafos": ["Com inicio = 10, fim = 0 e passo = -2, gere a lista de valores decrescentes."]},
                {"titulo": "Exemplo neutro", "exemplo": "print(list(range(6, 0, -2)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(range(inicio, fim, passo)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Sequência decrescente gerada! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(range(inicio, fim, passo)))."],
        },
        {
            "titulo": "Exibir contagem regressiva com for e range(n, 0, -1)",
            "objetivo": "Use for x in range(n, 0, -1): para imprimir cada valor com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Iterar sobre range(n, 0, -1) executa um passo por vez do valor n até 1."]},
                {"titulo": "História e contexto", "paragrafos": ["Execute a contagem regressiva de n = 5 até 1 na rede da Cidade 03."]},
                {"titulo": "Exemplo neutro", "exemplo": "for i in range(3, 0, -1):\n    print(i)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use for x in range(n, 0, -1): e imprima x com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem regressiva exibida! Energia atual: {energia}.",
            "dicas": ["Use range(n, 0, -1) dentro do laço for e chame print(x)."],
        },
    ],
}