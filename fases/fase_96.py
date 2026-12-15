# -*- coding: utf-8 -*-
"""Fase 96 — Criar funções que recebem listas e devolvem novas listas filtradas."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [15, 60, 80, 25, 95]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que receba uma lista e um limite, retorne os itens >= limite e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": [15, 60, 80, 25, 95]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Chame sua função de filtro com limite diferente (ex.: 70) e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 96,
    "titulo": "Fábrica de Filtros",
    "conceito_logica": "Encapsular filtragem em função parametrizada por limite",
    "boas_vindas_aria": "Fase 96: passar o limite como parâmetro torna sua função de filtro reutilizável em qualquer cenário.",
    "missoes": [
        {
            "titulo": "Criar função filtrar_acima(lista, limite)",
            "objetivo": "Defina uma função que retorne [x for x in lista if x >= limite], chame com leituras e 60 e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Receber o limite como parâmetro permite usar a mesma função para vários patamares sem duplicar código."]},
                {"titulo": "História e contexto", "paragrafos": ["Filtre leituras = [15, 60, 80, 25, 95] a partir do limite 60."]},
                {"titulo": "Exemplo neutro", "exemplo": "def maiores_que(nums, corte):\n    return [n for n in nums if n >= corte]\n\nprint(maiores_que([2, 10, 15], 10))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função de filtro com limite, chame com leituras e 60 e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Função de filtro criada e testada! Energia atual: {energia}.",
            "dicas": ["Retorne [x for x in lista if x >= limite] dentro da função."],
        },
        {
            "titulo": "Reutilizar função com novo limite (70)",
            "objetivo": "Chame sua função passando leituras e 70 e exiba a nova lista com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma função bem parametrizada muda o comportamento apenas trocando os argumentos na chamada."]},
                {"titulo": "História e contexto", "paragrafos": ["Aplique o mesmo filtro sobre leituras usando o limite 70."]},
                {"titulo": "Exemplo neutro", "exemplo": "def maiores_que(nums, corte):\n    return [n for n in nums if n >= corte]\n\nprint(maiores_que([2, 10, 15], 12))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Chame sua função de filtro com leituras e 70 e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Reutilização com novo limite confirmada! Energia atual: {energia}.",
            "dicas": ["Passe 70 como segundo argumento na chamada da função."],
        },
    ],
}