# -*- coding: utf-8 -*-
"""Fase 23 - Maior e Menor Valor."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para verificar se leitura > maior."
    if env.get("maior") != 110:
        return "Como leitura (110) é maior que maior (85), maior deve valer 110."
    if saida.strip() != "110":
        return "Exibe maior com print(maior)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para verificar se leitura < menor."
    if env.get("menor") != 18:
        return "Como leitura (18) é menor que menor (40), menor deve valer 18."
    if saida.strip() != "18":
        return "Exibe menor com print(menor)."
    return None


FASE = {
    "numero": 23,
    "titulo": "Extremos do Sistema",
    "boas_vindas_aria": "Além do maior pico, também é importante acompanhar o menor valor registrado na rede.",
    "missoes": [
        {
            "titulo": "Pico Máximo",
            "objetivo": "Com maior = 85 e leitura = 110, se leitura > maior atualiza maior = leitura e exibe maior.",
            "secoes": [
                {
                    "titulo": "Atualizando o máximo",
                    "paragrafos": [
                        "Comparamos o novo valor com maior usando >.",
                    ],
                    "exemplo": "top = 40\nnovo = 60\nif novo > top:\n    top = novo\nprint(top)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "maior": 85, "leitura": 110},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Pico máximo atualizado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if leitura > maior:.",
                "Dentro do if, faz maior = leitura.",
                "Fora do if, escreve print(maior).",
            ],
        },
        {
            "titulo": "Vale Mínimo",
            "objetivo": "Com menor = 40 e leitura = 18, se leitura < menor atualiza menor = leitura e exibe menor.",
            "secoes": [
                {
                    "titulo": "Atualizando o mínimo",
                    "paragrafos": [
                        "Para guardar o menor valor, usamos < na comparação.",
                    ],
                    "exemplo": "minimo = 50\natual = 22\nif atual < minimo:\n    minimo = atual\nprint(minimo)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "menor": 40, "leitura": 18},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Vale mínimo registrado! Energia atual: {energia}.",
            "dicas": [
                "Escreve if leitura < menor:.",
                "Dentro do if, faz menor = leitura.",
                "Exibe print(menor) ao final.",
            ],
        },
    ],
}