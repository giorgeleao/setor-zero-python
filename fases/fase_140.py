# -*- coding: utf-8 -*-
"""Fase 140 — Checkpoint da Cidade 03: consolidar grade, conjuntos e funções."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "matriz": [
            [20, 30, 50],
            [40, 10, 60],
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule e exiba a soma total de matriz com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores_a": ["Norte", "Sul"],
        "setores_b": ["Sul", "Leste"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a união de setores_a e setores_b com set(setores_a) | set(setores_b) usando print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m3(ctx):
    return {"energia": ctx.get("energia", 0), "soma_grade": 210, "corte": 200}


def _ver_m3(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que retorne e exiba se soma_grade >= corte com print()."
    return None


def _ef_m3(env, ini, saida):
    return int(ini.get("energia", 0)) + 15


FASE = {
    "numero": 140,
    "titulo": "Posto Central 03",
    "conceito_logica": "Consolidar matrizes, união de conjuntos e validação por função",
    "boas_vindas_aria": "Fase 140: reta final da Cidade 03! Complete as 3 missões.",
    "missoes": [
        {
            "titulo": "Somar todos os números da matriz",
            "objetivo": "Use print(sum(sum(linha) for linha in matriz)) para calcular o total da grade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar cada linha com sum() e agregar o resultado soma todos os elementos da matriz."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma total da grade matriz."]},
                {"titulo": "Exemplo neutro", "exemplo": "g = [[5, 5], [10, 10]]\nprint(sum(sum(l) for l in g))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some todos os elementos de matriz e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Soma da matriz calculada! Energia atual: {energia}.",
            "dicas": ["Use sum(sum(linha) for linha in matriz) dentro de print()."],
        },
        {
            "titulo": "Unir setores_a e setores_b sem duplicatas",
            "objetivo": "Use print(set(setores_a) | set(setores_b)) para exibir a união.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador | entre conjuntos une todos os elementos distintos das duas coleções."]},
                {"titulo": "História e contexto", "paragrafos": ["Junte setores_a e setores_b em um único conjunto de setores."]},
                {"titulo": "Exemplo neutro", "exemplo": 'x = ["a", "b"]\ny = ["b", "c"]\nprint(set(x) | set(y))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba set(setores_a) | set(setores_b) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "União de setores exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(set(setores_a) | set(setores_b))."],
        },
        {
            "titulo": "Confirmar corte da grade com função",
            "objetivo": "Defina uma função que compare soma_grade >= corte e exiba o resultado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Encapsular a comparação em uma função torna a regra reutilizável em outras etapas."]},
                {"titulo": "História e contexto", "paragrafos": ["Com soma_grade = 210 e corte = 200, confirme se o corte foi atingido."]},
                {"titulo": "Exemplo neutro", "exemplo": "def dentro_corte(val, lim):\n    return val >= lim\n\nprint(dentro_corte(120, 100))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina a função, chame com soma_grade e corte e exiba com print()."]},
            ],
            "inicial": _inicial_m3,
            "verificar": _ver_m3,
            "energia_final": _ef_m3,
            "sucesso": "Posto Central 03 concluído! Energia atual: {energia}.",
            "dicas": ["Defina uma função que compare soma_grade >= corte e exiba com print()."],
        },
    ],
}