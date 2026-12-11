# -*- coding: utf-8 -*-
"""Fase 11: Inventário das Células — listas, índices e len()."""
import ast


def _ini_11_1(ctx):
    return {"energia_base": ctx["energia"], "celulas": [10, 20, 30]}


def _ver_11_1(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.Subscript) for no in ast.walk(arvore))
    if not tem_sub:
        return "Acesse um item da lista celulas usando colchetes, como celulas[0]."
    if not saida.strip():
        return "Exiba o valor acessado usando print()."
    return None


def _eng_11_1(env, ini, saida):
    return ini["energia_base"] + 25


def _ini_11_2(ctx):
    return {"energia_base": ctx["energia"], "celulas": [10, 20, 30]}


def _ver_11_2(arvore, saida, env, ini):
    tem_len = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "len"
        for no in ast.walk(arvore)
    )
    if not tem_len:
        return "Use len(celulas) para descobrir quantos itens existem na lista."
    if not saida.strip():
        return "Mostre a quantidade com print()."
    return None


def _eng_11_2(env, ini, saida):
    return ini["energia_base"] + 30


FASE = {
    "numero": 11,
    "titulo": "Inventário das Células",
    "boas_vindas_aria": "Os depósitos do Setor Zero guardam lotes de energia em sequência. Vamos organizar esses valores com listas.",
    "missoes": [
        {
            "titulo": "Acessar Posição na Lista",
            "objetivo": "Acesse um elemento da lista celulas com colchetes (ex.: celulas[0]) e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "O depósito registrou a lista celulas = [10, 20, 30]. A ARIA precisa consultar uma posição específica para testar a linha.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Uma lista guarda vários valores em ordem dentro de colchetes [...].",
                        "Em Python, a contagem de posição (índice) começa no 0: o primeiro item é [0], o segundo é [1] e assim por diante.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Pegando a primeira cor de uma caixa de lápis:",
                    ],
                    "exemplo": 'cores = ["azul", "verde", "amarelo"]\nprint(cores[0])',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use celulas[...] para pegar um item da lista e mostre o resultado com print().",
                    ],
                },
            ],
            "inicial": _ini_11_1,
            "verificar": _ver_11_1,
            "energia_final": _eng_11_1,
            "sucesso": "Leitura por índice concluída no depósito! Energia: {energia}.",
            "dicas": [
                "Lembre-se de que o primeiro item fica no índice 0: celulas[0].",
                "Use colchetes [] após o nome da lista.",
                "Exiba o valor com print(...).",
            ],
        },
        {
            "titulo": "Medir Tamanho com len()",
            "objetivo": "Use len(celulas) para obter o tamanho da lista e exiba o resultado com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Novos lotes chegaram ao depósito e precisamos saber quantas células estão cadastradas na lista celulas.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "len (abreviação de 'length', comprimento/tamanho) informa quantos elementos existem dentro de uma lista ou texto.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Contando quantas frutas há em uma cesta:",
                    ],
                    "exemplo": 'frutas = ["maçã", "banana", "uva", "pera"]\nprint(len(frutas))',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Chame len(celulas) e exiba a quantidade com print().",
                    ],
                },
            ],
            "inicial": _ini_11_2,
            "verificar": _ver_11_2,
            "energia_final": _eng_11_2,
            "sucesso": "Tamanho do inventário conferido! Energia: {energia}.",
            "dicas": [
                "Escreva len(celulas) dentro de um print(...).",
                "Não esqueça de fechar todos os parênteses.",
                "A lista celulas já está disponível na missão.",
            ],
        },
    ],
}