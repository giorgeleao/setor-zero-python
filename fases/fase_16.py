# -*- coding: utf-8 -*-
"""Fase 16: Ficha dos Módulos — dicionários (chave e valor)."""
import ast


def _ini_16_1(ctx):
    return {"energia_base": ctx["energia"], "modulo": {"nome": "Farol", "potencia": 50}}


def _ver_16_1(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.Subscript) for no in ast.walk(arvore))
    if not tem_sub:
        return 'Acesse uma chave do dicionário modulo, como modulo["potencia"].'
    if not saida.strip():
        return "Exiba o valor consultado com print()."
    return None


def _eng_16_1(env, ini, saida):
    return ini["energia_base"] + 35


def _ini_16_2(ctx):
    return {"energia_base": ctx["energia"], "modulo": {"nome": "Farol", "potencia": 50}}


def _ver_16_2(arvore, saida, env, ini):
    tem_assign_sub = any(
        isinstance(no, ast.Assign)
        and any(isinstance(t, ast.Subscript) for t in no.targets)
        for no in ast.walk(arvore)
    )
    if not tem_assign_sub:
        return 'Atualize ou adicione uma chave em modulo, como modulo["potencia"] = 80.'
    if not saida.strip():
        return "Mostre o dicionário ou valor atualizado com print()."
    return None


def _eng_16_2(env, ini, saida):
    return ini["energia_base"] + 40


FASE = {
    "numero": 16,
    "titulo": "Ficha dos Módulos",
    "boas_vindas_aria": "Cada equipamento tem nome, status e potência. Vamos guardar dados com rótulos usando dicionários.",
    "missoes": [
        {
            "titulo": "Consultar Chave de um Dicionário",
            "objetivo": 'Acesse um valor de modulo usando colchetes (ex.: modulo["potencia"]) e mostre com print().',
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        'O sistema guardou os dados do equipamento em modulo = {"nome": "Farol", "potencia": 50}.',
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Um dicionário guarda pares de chave: valor entre chaves {...}.",
                        "Em vez de depender só da posição numérica, você busca pelo nome da chave entre colchetes.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Consultando o preço de um item em um cardápio:",
                    ],
                    "exemplo": 'item = {"prato": "Sopa", "preco": 18}\nprint(item["preco"])',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        'Leia uma chave de modulo (como "nome" ou "potencia") e exiba com print().',
                    ],
                },
            ],
            "inicial": _ini_16_1,
            "verificar": _ver_16_1,
            "energia_final": _eng_16_1,
            "sucesso": "Ficha do módulo consultada! Energia: {energia}.",
            "dicas": [
                'Use modulo["potencia"] ou modulo["nome"].',
                "Coloque o nome da chave entre aspas dentro dos colchetes.",
                "Exiba com print(...).",
            ],
        },
        {
            "titulo": "Atualizar Valor no Dicionário",
            "objetivo": 'Altere ou adicione uma chave em modulo (ex.: modulo["potencia"] = 80) e exiba com print().',
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A potência do módulo foi calibrada e precisa ser atualizada na ficha.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        'Atribuir um novo valor a dicionario["chave"] atualiza a chave se ela já existir ou cria uma nova se ainda não existir.',
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Atualizando a quantidade de páginas lidas em um livro:",
                    ],
                    "exemplo": 'leitura = {"titulo": "Contos", "pagina": 10}\nleitura["pagina"] = 24\nprint(leitura["pagina"])',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        'Atualize uma chave de modulo com = e mostre o resultado com print().',
                    ],
                },
            ],
            "inicial": _ini_16_2,
            "verificar": _ver_16_2,
            "energia_final": _eng_16_2,
            "sucesso": "Ficha do módulo atualizada! Energia: {energia}.",
            "dicas": [
                'Escreva algo como modulo["potencia"] = 75.',
                "Depois exiba com print(modulo) ou print(modulo[\"potencia\"]).",
                "Confira as aspas e colchetes.",
            ],
        },
    ],
}