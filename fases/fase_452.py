# -*- coding: utf-8 -*-
"""Fase 452 — Calcular eficiência percentual em função."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "ok": 18, "total": 20}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina eficiencia(ok, total) retornando round((ok / total) * 100, 1), chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "ok": 18, "total": 20}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba total - ok com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 452,
    "titulo": "Taxa de Eficiência",
    "conceito_logica": "Calcular (ok / total) * 100 em função e contabilizar falhas",
    "boas_vindas_aria": "Fase 452: eficiencia() resume a qualidade do lote em percentual.",
    "missoes": [
        {
            "titulo": "Criar eficiencia(ok, total) e calcular 18 de 20",
            "objetivo": "Defina eficiencia(ok, total) retornando round((ok / total) * 100, 1), chame e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Dividir acertos pelo total e multiplicar por 100 expressa a eficiência."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a eficiência de ok = 18 em total = 20."]},
                {"titulo": "Exemplo neutro", "exemplo": "def ef(a, b):\n    return round((a / b) * 100, 1)\n\nprint(ef(9, 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina eficiencia(ok, total), chame e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Eficiência calculada! Energia atual: {energia}.",
            "dicas": ["Retorne round((ok / total) * 100, 1) e chame print(eficiencia(ok, total))."],
        },
        {
            "titulo": "Exibir a quantidade de falhas com total - ok",
            "objetivo": "Use print(total - ok) para exibir o número de falhas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Subtrair ok de total mostra quantos itens não passaram no lote."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre quantas falhas ocorreram em total = 20 com ok = 18."]},
                {"titulo": "Exemplo neutro", "exemplo": "t, o = 10, 9\nprint(t - o)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba total - ok usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Falhas contabilizadas! Energia atual: {energia}.",
            "dicas": ["Escreva print(total - ok)."],
        },
    ],
}
