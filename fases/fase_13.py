# -*- coding: utf-8 -*-
"""Fase 13: Varredura de Cabos — percorrer listas diretamente com for."""
import ast


def _ini_13_1(ctx):
    return {"energia_base": ctx["energia"], "cabos": [15, 25, 40]}


def _ver_13_1(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if not tem_for:
        return "Use um laço for para percorrer a lista cabos."
    if len(linhas) < len(ini["cabos"]):
        return "Exiba cada valor percorrido da lista cabos usando print()."
    return None


def _eng_13_1(env, ini, saida):
    return ini["energia_base"] + sum(ini["cabos"]) // 2


def _ini_13_2(ctx):
    return {"energia_base": ctx["energia"], "cabos": [15, 25, 40]}


def _ver_13_2(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    if not tem_for:
        return "Use um laço for para somar os valores de cabos."
    total_esperado = sum(ini["cabos"])
    if str(total_esperado) not in saida:
        return f"Some todos os itens de cabos (total {total_esperado}) e mostre com print()."
    return None


def _eng_13_2(env, ini, saida):
    return ini["energia_base"] + sum(ini["cabos"])


FASE = {
    "numero": 13,
    "titulo": "Varredura de Cabos",
    "boas_vindas_aria": "Os cabos da rede têm cargas diferentes. Vamos percorrer a lista inteira para inspecionar e somar.",
    "missoes": [
        {
            "titulo": "Percorrer a Lista com for",
            "objetivo": "Use for item in cabos: e exiba cada valor com print(item).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A lista cabos = [15, 25, 40] guarda a capacidade de cada linha. Precisamos ler cada valor na ordem.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Além de usar range(), o for pode andar direto por uma lista: a cada volta, a variável pega o próximo elemento.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Mostrando cada nota musical de uma sequência:",
                    ],
                    "exemplo": 'notas = ["Dó", "Ré", "Mi"]\nfor nota in notas:\n    print(nota)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Percorra cabos com um laço for e exiba cada valor com print().",
                    ],
                },
            ],
            "inicial": _ini_13_1,
            "verificar": _ver_13_1,
            "energia_final": _eng_13_1,
            "sucesso": "Todos os cabos foram inspecionados! Energia: {energia}.",
            "dicas": [
                "Escreva for carga in cabos: (ou outro nome de variável).",
                "Indente print(carga) dentro do laço.",
                "Não é preciso escrever o índice manualmente.",
            ],
        },
        {
            "titulo": "Somar Valores Percorrendo a Lista",
            "objetivo": "Some todos os valores de cabos usando um laço for e exiba o total com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Agora precisamos saber a soma total de capacidade dos cabos da lista.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Combinar uma variável acumuladora (começando em 0) com for item in lista permite somar todos os valores.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Somando valores gastos em três compras:",
                    ],
                    "exemplo": "gastos = [10, 20, 15]\nsoma = 0\nfor g in gastos:\n    soma += g\nprint(soma)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use um laço for para somar os valores de cabos e exiba o total com print().",
                    ],
                },
            ],
            "inicial": _ini_13_2,
            "verificar": _ver_13_2,
            "energia_final": _eng_13_2,
            "sucesso": "Capacidade total dos cabos calculada! Energia: {energia}.",
            "dicas": [
                "Crie uma variável total = 0 antes do laço for.",
                "Dentro do for, some cada item: total += valor.",
                "Fora do laço, exiba com print(total).",
            ],
        },
    ],
}