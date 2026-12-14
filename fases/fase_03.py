# -*- coding: utf-8 -*-
"""Fase 03 — Operações matemáticas (+, -, *, /)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "a": 35, "b": 15}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule uma soma ou subtração e mostre o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "fator": 4, "blocos": 6}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule uma multiplicação ou divisão e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 3,
    "titulo": "Balanço de Carga",
    "conceito_logica": "Fazer contas com +, -, * e / e exibir o resultado",
    "boas_vindas_aria": "Fase 3: vamos usar o Python para calcular valores do sistema.",
    "missoes": [
        {
            "titulo": "Somar ou subtrair valores",
            "objetivo": "Faça uma conta com + ou - (usando a, b ou números) e mostre com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende a somar (+) e subtrair (-) em Python, usando números diretos ou variáveis já criadas.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O sistema disponibilizou a = 35 e b = 15 para testar o cálculo de carga.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "total = 20 + 10\nprint(total)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Calcule uma soma ou subtração e exiba o resultado com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Balanço aditivo calculado! Energia atual: {energia}.",
            "dicas": [
                "Use + ou - entre números ou variáveis como a e b.",
                "Não esqueça o print() para exibir o valor.",
            ],
        },
        {
            "titulo": "Multiplicar ou dividir valores",
            "objetivo": "Faça uma conta com * ou / (usando fator, blocos ou números) e mostre com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Em Python, * multiplica e / divide. Você pode combinar variáveis como fator e blocos para obter o resultado.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Agora o módulo precisa projetar o rendimento usando fator = 4 e blocos = 6.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "resultado = 8 * 2\nprint(resultado)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Calcule uma multiplicação ou divisão e exiba o resultado com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Projeção calculada! Energia atual: {energia}.",
            "dicas": [
                "Use * para multiplicar ou / para dividir.",
                "Mostre o resultado final com print().",
            ],
        },
    ],
}