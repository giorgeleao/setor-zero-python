# -*- coding: utf-8 -*-
"""Fase 22 - Acúmulo em Lotes com for."""
import ast


def _tem_for(arvore):
    return any(isinstance(no, ast.For) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_for(arvore):
        return "Usa um laço for com range(3) para acumular os lotes."
    if env.get("total") != 150:
        return "Com total = 60 e 3 lotes de 30, total deve chegar a 150."
    if saida.strip() != "150":
        return "Exibe total com print(total)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_for(arvore):
        return "Usa for com range(1, 4) para somar os passos."
    linhas = [x.strip() for x in saida.splitlines() if x.strip()]
    if linhas != ["10", "20", "30"]:
        return "Exibe 10, 20 e 30 a cada passo do laço."
    return None


FASE = {
    "numero": 22,
    "titulo": "Lotes em Sequência",
    "boas_vindas_aria": "Vamos somar lotes de energia em sequência e acompanhar cada etapa do ciclo.",
    "missoes": [
        {
            "titulo": "Soma de Três Lotes",
            "objetivo": "Com total = 60 e lote = 30, usa for _ in range(3): para somar lote em total e exibe total no final.",
            "secoes": [
                {
                    "titulo": "Acumulador em laço",
                    "paragrafos": [
                        "Cada repetição soma o valor de lote dentro de total.",
                    ],
                    "exemplo": "soma = 10\nfor _ in range(2):\n    soma += 20\nprint(soma)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "total": 60, "lote": 30},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Lotes somados com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Usa for _ in range(3): com dois-pontos.",
                "Dentro do for (4 espaços), escreve total += lote.",
                "Fora do for, escreve print(total).",
            ],
        },
        {
            "titulo": "Escala de Potência",
            "objetivo": "Usa for i in range(1, 4): para calcular valor = i * 10 e exibir valor a cada passo.",
            "secoes": [
                {
                    "titulo": "Usando o índice do range",
                    "paragrafos": [
                        "A variável do for muda a cada volta (1, 2 e 3) e pode entrar na conta.",
                    ],
                    "exemplo": "for n in range(1, 3):\n    x = n * 5\n    print(x)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"]},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Escala de potência registrada! Energia atual: {energia}.",
            "dicas": [
                "Escreve for i in range(1, 4):.",
                "Dentro do for, calcula valor = i * 10 e depois print(valor).",
                "Confere se print(valor) está recuado dentro do for.",
            ],
        },
    ],
}