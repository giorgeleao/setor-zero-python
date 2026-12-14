# -*- coding: utf-8 -*-
"""Fase 30 — Desafio integrador: combinar funções, listas, dicionários e decisões."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [40, 65, 80, 55]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule a média de leituras (soma dividida pela quantidade) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "geradores": [
            {"id": "G1", "ativo": True},
            {"id": "G2", "ativo": False},
            {"id": "G3", "ativo": True},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Percorra a lista geradores e exiba os ids que estiverem com ativo == True usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "geracao_total": 240, "consumo": 190}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que avalie saldo (geracao_total - consumo) com if/else e exiba com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 30,
    "titulo": "Central Integrada",
    "conceito_logica": "Integrar listas de dicionários, média e funções com decisão",
    "boas_vindas_aria": "Fase 30: hora de unir tudo em 3 missões da Central Integrada!",
    "missoes": [
        {
            "titulo": "Calcular média de leituras",
            "objetivo": "Calcule a média de leituras usando sum(leituras) / len(leituras) e exiba com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "A média aritmética de uma lista é obtida dividindo a soma (sum) pela quantidade de elementos (len).",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A central recebeu leituras = [40, 65, 80, 55] e precisa do valor médio da operação.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "notas = [6, 8, 10]\nmedia = sum(notas) / len(notas)\nprint(media)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Calcule a média da lista leituras e mostre o resultado com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Média operacional calculada! Energia atual: {energia}.",
            "dicas": [
                "Use sum(leituras) / len(leituras) e exiba com print().",
            ],
        },
        {
            "titulo": "Filtrar geradores ativos em lista de dicionários",
            "objetivo": "Percorra geradores com for e imprima o \"id\" daqueles com g[\"ativo\"] == True.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Quando uma lista guarda dicionários, cada volta do for entrega um dicionário que pode ser lido por chave.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A lista geradores traz três dicionários com chaves \"id\" e \"ativo\". Liste apenas os ativos.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'itens = [{"cod": "X", "ok": True}, {"cod": "Y", "ok": False}]\nfor it in itens:\n    if it["ok"]:\n        print(it["cod"])',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Percorra geradores e exiba com print() o \"id\" dos geradores ativos.",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Geradores ativos listados! Energia atual: {energia}.",
            "dicas": [
                "Use for g in geradores: e dentro dele if g[\"ativo\"]: print(g[\"id\"]).",
            ],
        },
        {
            "titulo": "Avaliar balanço energético com função",
            "objetivo": "Crie uma função que compare geracao_total e consumo com if/else e exiba o resultado com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Encapsular regras de decisão dentro de uma função torna o código limpo e fácil de testar com diferentes valores.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Com geracao_total = 240 e consumo = 190, crie uma função que informe se o balanço é positivo ou negativo.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'def avaliar(ent, sai):\n    if ent >= sai:\n        return "Positivo"\n    return "Deficit"\n\nprint(avaliar(100, 80))',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Defina uma função de balanço, chame-a com geracao_total e consumo e exiba com print().",
                    ],
                },
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Central Integrada concluída com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Crie def balanco(g, c): com if g >= c: e chame print(balanco(geracao_total, consumo)).",
            ],
        },
    ],
}