# -*- coding: utf-8 -*-
"""Fase 15: Radar de Sensores — busca e filtragem com if dentro de for."""
import ast


def _ini_15_1(ctx):
    return {"energia_base": ctx["energia"], "leituras": [12, 85, 40, 95, 22]}


def _ver_15_1(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    if not tem_for or not tem_if:
        return "Combine um laço for com um if para filtrar as leituras."
    if not saida.strip():
        return "Exiba as leituras filtradas com print()."
    return None


def _eng_15_1(env, ini, saida):
    return ini["energia_base"] + 35


def _ini_15_2(ctx):
    return {"energia_base": ctx["energia"], "leituras": [12, 85, 40, 95, 22], "limite": 80}


def _ver_15_2(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    if not tem_for or not tem_if:
        return "Use for e if comparando cada leitura com limite."
    if not saida.strip():
        return "Mostre o resultado da filtragem com print()."
    return None


def _eng_15_2(env, ini, saida):
    return ini["energia_base"] + 40


FASE = {
    "numero": 15,
    "titulo": "Radar de Sensores",
    "boas_vindas_aria": "Os sensores enviaram várias leituras misturadas. Vamos filtrar apenas os valores que chamam atenção.",
    "missoes": [
        {
            "titulo": "Filtrar Leituras Altas com for + if",
            "objetivo": "Percorra leituras com for e use if para exibir com print() valores maiores que 50.",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A lista leituras = [12, 85, 40, 95, 22] mistura valores baixos e picos altos. Queremos destacar os picos.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Colocar um if dentro de um for permite testar cada item da lista um por um e agir só quando a condição for atendida.",
                        "Repare nos dois níveis de recuo: primeiro o recuo do for, depois um recuo maior dentro do if.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Listando apenas temperaturas acima de 30 graus:",
                    ],
                    "exemplo": 'temperaturas = [24, 33, 28, 36]\nfor temp in temperaturas:\n    if temp > 30:\n        print("Alta:", temp)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use for e if sobre leituras para mostrar valores acima de 50 com print().",
                    ],
                },
            ],
            "inicial": _ini_15_1,
            "verificar": _ver_15_1,
            "energia_final": _eng_15_1,
            "sucesso": "Picos de leitura filtrados no radar! Energia: {energia}.",
            "dicas": [
                "Escreva for valor in leituras: e dentro dele if valor > 50:.",
                "Indente o print(...) mais uma vez para ficar dentro do if.",
                "Verifique os dois-pontos (:) ao final do for e do if.",
            ],
        },
        {
            "titulo": "Contar Alertas Acima do Limite",
            "objetivo": "Use for e if com limite (80) para contar ou exibir leituras acima de limite.",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "O radar agora usa limite = 80 para identificar alertas críticos em leituras.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Juntar filtro (if) com contagem (contador += 1) é um padrão clássico da lógica de programação.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Contando quantas pontuações passaram de 10:",
                    ],
                    "exemplo": "pontos_lista = [4, 12, 18, 7]\nmeta = 10\ncont = 0\nfor p in pontos_lista:\n    if p > meta:\n        cont += 1\nprint(cont)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use for e if comparando com limite e exiba o resultado com print().",
                    ],
                },
            ],
            "inicial": _ini_15_2,
            "verificar": _ver_15_2,
            "energia_final": _eng_15_2,
            "sucesso": "Alertas críticos analisados pelo radar! Energia: {energia}.",
            "dicas": [
                "Compare cada item de leituras com limite dentro de um if.",
                "Exiba a contagem ou os valores com print().",
                "Confira a indentação de cada bloco.",
            ],
        },
    ],
}