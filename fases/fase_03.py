# -*- coding: utf-8 -*-
"""Fase 03 - Cálculos de Rede (+, -, *, /)."""
import ast


def _tem_operador(arvore, tipo_op):
    for no in ast.walk(arvore):
        if isinstance(no, ast.BinOp) and isinstance(no.op, tipo_op):
            return True
    return False


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_operador(arvore, ast.Add):
        return "Usa o operador + para somar gerador_a e gerador_b."
    if env.get("total") != 120:
        return "Guarda a soma de gerador_a + gerador_b na variável total."
    if saida.strip() != "120":
        return "Exibe o valor de total com print(total)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not (_tem_operador(arvore, ast.Mult) and _tem_operador(arvore, ast.Sub)):
        return "Calcula usando multiplicação (*) e subtração (-)."
    if env.get("saldo") != 110:
        return "O saldo final deve ser 110 (4 painéis de 35 menos consumo de 30)."
    if saida.strip() != "110":
        return "Exibe o valor de saldo usando print(saldo)."
    return None


FASE = {
    "numero": 3,
    "titulo": "Cálculos de Rede",
    "boas_vindas_aria": "Com variáveis prontas, vamos fazer o sistema calcular produção e consumo da rede.",
    "missoes": [
        {
            "titulo": "Soma de Geradores",
            "objetivo": "As variáveis gerador_a (75) e gerador_b (45) já existem. Calcula total = gerador_a + gerador_b e exibe total.",
            "secoes": [
                {
                    "titulo": "Operadores aritméticos",
                    "paragrafos": [
                        "Python calcula expressões matemáticas usando + (soma), - (subtração), * (multiplicação) e / (divisão).",
                    ],
                    "exemplo": "a = 10\nb = 15\nsoma = a + b\nprint(soma)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "gerador_a": 75, "gerador_b": 45},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Cálculo exato! A Estação Térmica foi conectada. Energia atual: {energia}.",
            "dicas": [
                "Não precisas recriar gerador_a nem gerador_b; elas já estão carregadas.",
                "Escreve total = gerador_a + gerador_b.",
                "Depois usa print(total) para mostrar o resultado.",
            ],
        },
        {
            "titulo": "Balanço de Consumo",
            "objetivo": "Com paineis = 4, potencia = 35 e consumo = 30 já definidos, calcula saldo = paineis * potencia - consumo e exibe saldo.",
            "secoes": [
                {
                    "titulo": "Prioridade nas contas",
                    "paragrafos": [
                        "Assim como na matemática, * e / são calculados antes de + e -.",
                    ],
                    "exemplo": "resultado = 3 * 10 - 5\nprint(resultado)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "paineis": 4, "potencia": 35, "consumo": 30},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Balanço estabilizado! O Setor Residencial Norte recebeu energia. Energia atual: {energia}.",
            "dicas": [
                "Usa * para multiplicar paineis por potencia.",
                "Subtrai consumo na mesma expressão: saldo = paineis * potencia - consumo.",
                "Finaliza com print(saldo).",
            ],
        },
    ],
}