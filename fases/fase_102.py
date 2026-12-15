# -*- coding: utf-8 -*-
"""Fase 102 — Percorrer linhas e colunas com laços for aninhados."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "blocos": [[5, 15], [25, 35]]}


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 4:
        return "Use dois laços for aninhados para imprimir cada valor de blocos com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "blocos": [[5, 15], [25, 35]]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Achate blocos em uma lista simples [v for linha in blocos for v in linha] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 102,
    "titulo": "Varredura em Grade",
    "conceito_logica": "Percorrer estruturas bidimensionais com for aninhado e flatten",
    "boas_vindas_aria": "Fase 102: um for externo passa pelas linhas e um for interno passa pelos valores de cada linha.",
    "missoes": [
        {
            "titulo": "Imprimir cada elemento de blocos com for aninhado",
            "objetivo": "Use for linha in blocos: e dentro dele for val in linha: print(val).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Laços aninhados percorrem cada sublista por completo antes de avançar para a próxima linha."]},
                {"titulo": "História e contexto", "paragrafos": ["Inspecione cada célula da matriz blocos = [[5, 15], [25, 35]]."]},
                {"titulo": "Exemplo neutro", "exemplo": "mat = [[1, 2], [3, 4]]\nfor l in mat:\n    for item in l:\n        print(item)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use dois for aninhados para exibir cada número de blocos com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Varredura completa da grade! Energia atual: {energia}.",
            "dicas": ["Indente o segundo for dentro do primeiro, e o print() dentro do segundo."],
        },
        {
            "titulo": "Achatar matriz em lista única",
            "objetivo": "Use [val for linha in blocos for val in linha] e exiba a lista simples com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma list comprehension com dois for transforma uma lista de listas em uma única lista plana."]},
                {"titulo": "História e contexto", "paragrafos": ["Converta blocos em uma sequência única para envio."]},
                {"titulo": "Exemplo neutro", "exemplo": "mat = [[1, 2], [3, 4]]\nplana = [x for l in mat for x in l]\nprint(plana)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Achate blocos em uma lista plana e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Matriz achatada em sequência única! Energia atual: {energia}.",
            "dicas": ["Escreva [val for linha in blocos for val in linha] dentro de print()."],
        },
    ],
}