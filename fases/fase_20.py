# -*- coding: utf-8 -*-
"""Fase 20: Núcleo do Bloco 2 — função que processa uma lista e retorna resultado."""
import ast


def _ini_20_1(ctx):
    return {"energia_base": ctx["energia"], "blocos_carga": [10, 20, 30]}


def _ver_20_1(arvore, saida, env, ini):
    tem_def = any(isinstance(no, ast.FunctionDef) for no in ast.walk(arvore))
    tem_loop = any(isinstance(no, (ast.For, ast.While)) for no in ast.walk(arvore))
    tem_call = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id not in ("print", "range", "len", "sum", "int", "max", "min", "sorted")
        for no in ast.walk(arvore)
    )
    if not tem_def or not tem_loop or not tem_call:
        return "Crie uma função (def) com um laço (for/while) que processe blocos_carga e chame a função."
    if not saida.strip():
        return "Exiba o resultado com print()."
    return None


def _eng_20_1(env, ini, saida):
    return ini["energia_base"] + 50


def _ini_20_2(ctx):
    return {"energia_base": ctx["energia"], "blocos_carga": [10, 20, 30], "bonus": 15}


def _ver_20_2(arvore, saida, env, ini):
    tem_def = any(isinstance(no, ast.FunctionDef) for no in ast.walk(arvore))
    tem_return = any(isinstance(no, ast.Return) for no in ast.walk(arvore))
    tem_call = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id not in ("print", "range", "len", "sum", "int", "max", "min", "sorted")
        for no in ast.walk(arvore)
    )
    if not tem_def or not tem_return or not tem_call:
        return "Defina uma função com return que combine blocos_carga e bonus, e chame a função."
    if not saida.strip():
        return "Exiba o resultado final com print()."
    return None


def _eng_20_2(env, ini, saida):
    return ini["energia_base"] + 60


FASE = {
    "numero": 20,
    "titulo": "Núcleo do Bloco 2",
    "boas_vindas_aria": "Chegamos ao fechamento do Bloco 2! Vamos unir funções, listas e lógica para consolidar sua base em Python.",
    "missoes": [
        {
            "titulo": "Função que Percorre a Lista",
            "objetivo": "Crie uma função (def) com um laço que leia blocos_carga ([10, 20, 30]), chame a função e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "O núcleo do Bloco 2 reúne os lotes de blocos_carga = [10, 20, 30]. Uma função organizada facilita repetir a leitura sempre que precisar.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Unir o que aprendemos no Bloco 1 (variáveis, condições, laços, funções) com o Bloco 2 (listas, textos, dicionários, tratamento de erros) é o coração da lógica de programação.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Uma função que percorre uma lista de preços e mostra cada valor:",
                    ],
                    "exemplo": 'def mostrar_precos(lista_precos):\n    for p in lista_precos:\n        print("Item:", p)\n\nmostrar_precos([5, 8, 12])',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Defina uma função com laço, chame-a passando blocos_carga e exiba o resultado com print().",
                    ],
                },
            ],
            "inicial": _ini_20_1,
            "verificar": _ver_20_1,
            "energia_final": _eng_20_1,
            "sucesso": "Núcleo do Bloco 2 energizado! Energia: {energia}.",
            "dicas": [
                "Crie def calcular_nucleo(lista): com um laço for dentro.",
                "Chame a função passando blocos_carga.",
                "Use print(...) para mostrar a saída.",
            ],
        },
        {
            "titulo": "Função com return e Bônus",
            "objetivo": "Defina uma função com return usando blocos_carga e bonus (15), chame-a e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Para selar o Bloco 2, a função deve somar blocos_carga, incluir bonus = 15 e devolver o resultado com return.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Funções que calculam e retornam um valor (return) podem ter seu resultado exibido ou reaproveitado em outras partes do código.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Função que soma uma lista e adiciona um extra:",
                    ],
                    "exemplo": "def somar_com_extra(valores, extra):\n    total = 0\n    for v in valores:\n        total += v\n    return total + extra\n\nprint(somar_com_extra([3, 7], 5))",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Crie uma função com return somando blocos_carga e bonus, chame-a e exiba com print().",
                    ],
                },
            ],
            "inicial": _ini_20_2,
            "verificar": _ver_20_2,
            "energia_final": _eng_20_2,
            "sucesso": "Bloco 2 concluído com excelência no Setor Zero! Energia: {energia}.",
            "dicas": [
                "Use return dentro da função para devolver o valor calculado.",
                "Chame a função e exiba o resultado com print(...).",
                "Verifique a indentação de todas as linhas.",
            ],
        },
    ],
}