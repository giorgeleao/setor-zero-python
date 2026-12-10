# -*- coding: utf-8 -*-
"""Fase 34 - Contagem e Soma em Faixa."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para verificar se carga está entre 20 e 60 (inclusive)."
    if env.get("qtd_faixa") != 2 or env.get("soma_faixa") != 80:
        return "Com qtd_faixa = 1, soma_faixa = 35 e carga = 45, qtd_faixa deve ir para 2 e soma_faixa para 80."
    if saida.strip() != "2 80":
        return "Exibe qtd_faixa e soma_faixa com print(qtd_faixa, soma_faixa)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para verificar se valor > 50."
    if env.get("acima") != 2 or env.get("soma_acima") != 160:
        return "Com acima = 1, soma_acima = 90 e valor = 70, acima deve ir para 2 e soma_acima para 160."
    if saida.strip() != "2 160":
        return "Exibe acima e soma_acima com print(acima, soma_acima)."
    return None


FASE = {
    "numero": 34,
    "titulo": "Janelas de Medição",
    "boas_vindas_aria": "Vamos contar quantas leituras entram na faixa desejada e somar apenas os valores dessa faixa.",
    "missoes": [
        {
            "titulo": "Faixa de 20 a 60",
            "objetivo": "Com qtd_faixa = 1, soma_faixa = 35 e carga = 45: se carga >= 20 and carga <= 60, soma 1 em qtd_faixa e carga em soma_faixa; exibe print(qtd_faixa, soma_faixa).",
            "secoes": [
                {
                    "titulo": "Contar e somar juntos",
                    "paragrafos": [
                        "Dentro do mesmo if, podemos atualizar tanto o contador de quantidade quanto o acumulador da soma.",
                    ],
                    "exemplo": "qtd = 0\nsoma = 0\nv = 30\nif v >= 10 and v <= 50:\n    qtd += 1\n    soma += v",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "qtd_faixa": 1,
                "soma_faixa": 35,
                "carga": 45,
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Janela de medição atualizada! Energia atual: {energia}.",
            "dicas": [
                "Escreve if carga >= 20 and carga <= 60: com dois-pontos.",
                "Dentro do if, faz qtd_faixa += 1 e soma_faixa += carga.",
                "Exibe print(qtd_faixa, soma_faixa) ao final.",
            ],
        },
        {
            "titulo": "Acima de 50",
            "objetivo": "Com acima = 1, soma_acima = 90 e valor = 70: se valor > 50, soma 1 em acima e valor em soma_acima; exibe print(acima, soma_acima).",
            "secoes": [
                {
                    "titulo": "Filtrando valores altos",
                    "paragrafos": [
                        "Apenas os valores maiores que 50 entram na contagem e na soma.",
                    ],
                    "exemplo": "c = 0\nt = 0\nx = 80\nif x > 50:\n    c += 1\n    t += x",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "acima": 1,
                "soma_acima": 90,
                "valor": 70,
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Registros acima de 50 contabilizados! Energia atual: {energia}.",
            "dicas": [
                "Escreve if valor > 50: com dois-pontos.",
                "Dentro do if, faz acima += 1 e soma_acima += valor.",
                "Exibe print(acima, soma_acima) no final.",
            ],
        },
    ],
}