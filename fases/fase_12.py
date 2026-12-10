# -*- coding: utf-8 -*-
"""Fase 12 - Somatórios e Médias."""
import ast


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for(arvore):
        return "Usa um laço for com range(4) para somar os 4 lotes."
    if env.get("soma") != 120:
        return "Cada lote vale 30; em 4 lotes, soma deve chegar a 120."
    if saida.strip() != "120":
        return "Exibe o total acumulado com print(soma)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore):
        return "Usa for para acumular os valores antes de calcular a média."
    if env.get("media") != 30:
        return "A soma de 4 leituras de 30 é 120; dividindo por 4, media deve ser 30."
    if saida.strip() != "30":
        return "Exibe o valor de media com print(media)."
    return None


FASE = {
    "numero": 12,
    "titulo": "Médias de Telemetria",
    "boas_vindas_aria": "Para analisar dados do setor, vamos somar leituras repetidas e calcular a média.",
    "missoes": [
        {
            "titulo": "Soma de Lotes",
            "objetivo": "Com soma = 0 e lote = 30, usa for _ in range(4): para somar lote em soma e exibe soma no final.",
            "secoes": [
                {
                    "titulo": "Acumulando em um laço",
                    "paragrafos": [
                        "Começamos uma variável acumuladora com 0 antes do laço e adicionamos o valor a cada repetição.",
                    ],
                    "exemplo": "total = 0\npasso = 15\nfor _ in range(2):\n    total += passo\nprint(total)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "soma": 0, "lote": 30},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Soma dos lotes registrada! Energia atual: {energia}.",
            "dicas": [
                "Dentro do for _ in range(4):, escreve soma += lote.",
                "Fora do for, escreve print(soma).",
                "Não zeres soma dentro do laço.",
            ],
        },
        {
            "titulo": "Média de Quatro Leituras",
            "objetivo": "Com soma = 0, leitura = 30 e qtd = 4, soma leitura 4 vezes com for, calcula media = soma // qtd e exibe media.",
            "secoes": [
                {
                    "titulo": "Média aritmética",
                    "paragrafos": [
                        "A média é a soma total dividida pela quantidade de itens.",
                        "Aqui usamos // para manter o resultado como número inteiro.",
                    ],
                    "exemplo": "s = 60\nq = 3\nm = s // q\nprint(m)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "soma": 0, "leitura": 30, "qtd": 4},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Média de telemetria calculada! Energia atual: {energia}.",
            "dicas": [
                "Primeiro acumula soma += leitura dentro de for _ in range(qtd):",
                "Depois do laço, calcula media = soma // qtd.",
                "Termina exibindo print(media).",
            ],
        },
    ],
}