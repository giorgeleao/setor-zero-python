# -*- coding: utf-8 -*-
"""Fase 25 — Contar quantos itens atendem a uma condição em uma lista."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "status_nos": ["OK", "FALHA", "OK", "OK", "FALHA"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos itens 'OK' existem em status_nos e exiba a contagem com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "temperaturas": [22, 38, 41, 27, 35]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantas temperaturas estão acima de 30 e mostre o total com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 25,
    "titulo": "Contador de Ocorrências",
    "conceito_logica": "Usar uma variável contadora com for e if para contar ocorrências",
    "boas_vindas_aria": "Fase 25: contar quantos elementos satisfazem uma regra é um padrão clássico da lógica.",
    "missoes": [
        {
            "titulo": "Contar nós ativos ('OK')",
            "objetivo": "Crie um contador = 0, some +1 para cada \"OK\" em status_nos e exiba com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Uma variável contadora começa em 0 antes do laço for e ganha += 1 toda vez que a condição do if for verdadeira.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A lista status_nos tem [\"OK\", \"FALHA\", \"OK\", \"OK\", \"FALHA\"]. Quantos nós estão \"OK\"?",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'sinais = ["A", "B", "A"]\nqtd = 0\nfor s in sinais:\n    if s == "A":\n        qtd += 1\nprint(qtd)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Conte quantos itens de status_nos são iguais a \"OK\" e imprima o total com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Nós ativos contabilizados! Energia atual: {energia}.",
            "dicas": [
                "Inicie ativos = 0 antes do for.",
                "Dentro do for, se item == \"OK\", faça ativos += 1; no fim, print(ativos).",
            ],
        },
        {
            "titulo": "Contar temperaturas críticas (> 30)",
            "objetivo": "Conte quantos valores em temperaturas são > 30 e exiba o resultado com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O mesmo padrão de contador funciona com comparações numéricas (>, <, >=, <=) dentro de um laço.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A lista temperaturas registra [22, 38, 41, 27, 35]. Quantas leituras passaram de 30 graus?",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "pontos = [5, 12, 18, 7]\naltos = 0\nfor p in pontos:\n    if p > 10:\n        altos += 1\nprint(altos)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Percorra temperaturas, conte quantas são > 30 e exiba com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Alertas térmicos contados! Energia atual: {energia}.",
            "dicas": [
                "Use um contador começando em 0 antes do laço for.",
                "Incremente com += 1 quando a temperatura for > 30.",
            ],
        },
    ],
}