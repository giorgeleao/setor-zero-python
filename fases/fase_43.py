# -*- coding: utf-8 -*-
"""Fase 43 — Percorrer grades 2D com laços for aninhados."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "grade": [[1, 2], [3, 4]]}


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 4:
        return "Use dois laços for aninhados para percorrer grade e imprimir todos os 4 números com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "grade": [[1, 2], [3, 4]]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Some todos os valores da matriz grade e exiba o total com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 43,
    "titulo": "Matriz de Células",
    "conceito_logica": "Percorrer listas dentro de listas com laços for aninhados",
    "boas_vindas_aria": "Fase 43: um laço dentro de outro permite varrer linhas e colunas de uma matriz.",
    "missoes": [
        {
            "titulo": "Imprimir cada elemento da grade 2x2",
            "objetivo": "Use for linha in grade: e dentro dele for cel in linha: com print(cel).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando uma lista contém outras listas, o primeiro for percorre cada linha e o segundo for percorre cada item da linha."]},
                {"titulo": "História e contexto", "paragrafos": ["O painel solar tem 4 células organizadas em grade = [[1, 2], [3, 4]]."]},
                {"titulo": "Exemplo neutro", "exemplo": "mat = [[10, 20], [30, 40]]\nfor l in mat:\n    for v in l:\n        print(v)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra grade com dois for aninhados e imprima cada célula com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Todas as células varridas! Energia atual: {energia}.",
            "dicas": ["O segundo for precisa estar indentado dentro do primeiro."],
        },
        {
            "titulo": "Somar todos os valores da matriz",
            "objetivo": "Use um acumulador total = 0 nos laços aninhados sobre grade e exiba print(total).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar acumulador com laços aninhados soma todos os elementos de uma grade."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma total das 4 células da matriz grade."]},
                {"titulo": "Exemplo neutro", "exemplo": "mat = [[1, 2], [3, 4]]\ns = 0\nfor l in mat:\n    for v in l:\n        s += v\nprint(s)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Acumule todos os números de grade e exiba o resultado com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma da matriz concluída! Energia atual: {energia}.",
            "dicas": ["Inicie total = 0 antes dos laços e faça total += cel no laço interno."],
        },
    ],
}