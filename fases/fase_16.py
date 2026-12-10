# -*- coding: utf-8 -*-
"""Fase 16 - Média por Categoria Específica."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para filtrar apenas quando categoria == 1."
    if env.get("soma_cat1") != 150 or env.get("qtd_cat1") != 2:
        return "Com categoria = 1 e valor = 50, soma_cat1 deve ir para 150 e qtd_cat1 para 2."
    if saida.strip() != "75":
        return "Calcula media = soma_cat1 // qtd_cat1 (150 // 2 = 75) e exibe media."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if para somar apenas quando categoria == 2."
    if env.get("soma_cat2") != 180 or env.get("qtd_cat2") != 3:
        return "Com categoria = 2 e valor = 60, soma_cat2 deve ir para 180 e qtd_cat2 para 3."
    if saida.strip() != "60":
        return "Calcula media = soma_cat2 // qtd_cat2 (180 // 3 = 60) e exibe media."
    return None


FASE = {
    "numero": 16,
    "titulo": "Média por Grupo",
    "boas_vindas_aria": "Nem sempre queremos a média de tudo: às vezes precisamos da média de apenas um grupo.",
    "missoes": [
        {
            "titulo": "Média do Grupo 1",
            "objetivo": "Com soma_cat1 = 100, qtd_cat1 = 1, categoria = 1 e valor = 50: se categoria == 1 soma valor em soma_cat1 e 1 em qtd_cat1; calcula media = soma_cat1 // qtd_cat1 e exibe media.",
            "secoes": [
                {
                    "titulo": "Filtrar antes da média",
                    "paragrafos": [
                        "Para calcular a média de um grupo, guardamos separadamente a soma e a quantidade desse grupo.",
                        "Depois dividimos a soma do grupo pela quantidade desse mesmo grupo.",
                    ],
                    "exemplo": "s = 40\nq = 1\nif cat == 1:\n    s += 20\n    q += 1\nmed = s // q\nprint(med)",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "soma_cat1": 100,
                "qtd_cat1": 1,
                "categoria": 1,
                "valor": 50,
            },
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Média do grupo 1 calculada com precisão! Energia atual: {energia}.",
            "dicas": [
                "Dentro de if categoria == 1:, atualiza soma_cat1 += valor e qtd_cat1 += 1.",
                "Fora do if, calcula media = soma_cat1 // qtd_cat1.",
                "Exibe print(media) no final.",
            ],
        },
        {
            "titulo": "Média do Grupo 2",
            "objetivo": "Com soma_cat2 = 120, qtd_cat2 = 2, categoria = 2 e valor = 60: se categoria == 2 soma valor em soma_cat2 e 1 em qtd_cat2; calcula media = soma_cat2 // qtd_cat2 e exibe media.",
            "secoes": [
                {
                    "titulo": "Separando os acumuladores",
                    "paragrafos": [
                        "Manter soma e quantidade do grupo certos evita misturar valores de outros setores.",
                    ],
                    "exemplo": "s = 80\nq = 2\nif cat == 2:\n    s += 40\n    q += 1\nmed = s // q\nprint(med)",
                }
            ],
            "inicial": lambda ctx: {
                "energia": ctx["energia"],
                "soma_cat2": 120,
                "qtd_cat2": 2,
                "categoria": 2,
                "valor": 60,
            },
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 45,
            "sucesso": "Média do grupo 2 registrada! Energia atual: {energia}.",
            "dicas": [
                "Dentro de if categoria == 2:, faz soma_cat2 += valor e qtd_cat2 += 1.",
                "Calcula media = soma_cat2 // qtd_cat2.",
                "Exibe print(media).",
            ],
        },
    ],
}