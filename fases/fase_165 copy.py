# -*- coding: utf-8 -*-
"""Fase 165 — Criar funções de validação de faixa numérica."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "nivel": 65, "minimo": 50, "maximo": 90}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que verifique se um valor está entre minimo e maximo (minimo <= x <= maximo) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [40, 65, 95], "minimo": 50, "maximo": 90}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use sua função de faixa para filtrar os valores de valores que estão dentro de [minimo, maximo] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 165,
    "titulo": "Validador de Faixa",
    "conceito_logica": "Encapsular teste de intervalo (minimo <= x <= maximo) em função booleana",
    "boas_vindas_aria": "Fase 165: encadeamentos como minimo <= x <= maximo deixam a checagem de faixa direta e legível.",
    "missoes": [
        {
            "titulo": "Criar na_faixa(x, lo, hi) e testar nivel",
            "objetivo": "Defina na_faixa(x, lo, hi) retornando lo <= x <= hi, chame com nivel, minimo, maximo e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Em Python, lo <= x <= hi verifica simultaneamente se x é maior ou igual a lo e menor ou igual a hi."]},
                {"titulo": "História e contexto", "paragrafos": ["Verifique se nivel = 65 está entre minimo = 50 e maximo = 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dentro(n, a, b):\n    return a <= n <= b\n\nprint(dentro(15, 10, 20))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina na_faixa(x, lo, hi), chame com nivel, minimo, maximo e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Faixa numérica validada por função! Energia atual: {energia}.",
            "dicas": ["Retorne lo <= x <= hi na função e chame print(na_faixa(nivel, minimo, maximo))."],
        },
        {
            "titulo": "Filtrar valores dentro de [minimo, maximo] com na_faixa",
            "objetivo": "Use [v for v in valores if na_faixa(v, minimo, maximo)] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar uma função booleana dentro do if de uma list comprehension reutiliza sua regra em listas."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de valores = [40, 65, 95] apenas os que ficam entre 50 e 90."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dentro(n, a, b):\n    return a <= n <= b\n\nxs = [5, 15, 25]\nprint([x for x in xs if dentro(x, 10, 20)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre valores com na_faixa(v, minimo, maximo) e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valores dentro da faixa filtrados! Energia atual: {energia}.",
            "dicas": ["Use [v for v in valores if na_faixa(v, minimo, maximo)] dentro de print()."],
        },
    ],
}
