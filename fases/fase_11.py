# -*- coding: utf-8 -*-
"""Fase 11 — Acessar elementos específicos de uma lista por índice."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "setores": ["Alfa", "Beta", "Gama", "Delta"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Acesse um item da lista setores (como setores[0]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "setores": ["Alfa", "Beta", "Gama", "Delta"]}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Exiba pelo menos dois elementos da lista setores usando índices (ex.: setores[0] e setores[-1])."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 11,
    "titulo": "Coordenada da Lista",
    "conceito_logica": "Acessar posições de uma lista com índices [0], [1] e [-1]",
    "boas_vindas_aria": "Fase 11: em Python, a contagem de listas começa no índice 0.",
    "missoes": [
        {
            "titulo": "Ler o primeiro item com índice [0]",
            "objetivo": "Use print(setores[0]) (ou outro índice válido) para mostrar um item da lista.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende que o primeiro item de uma lista fica na posição 0 (setores[0]), e não na posição 1.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A lista setores tem quatro pontos de controle: [\"Alfa\", \"Beta\", \"Gama\", \"Delta\"].",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'rotas = ["Norte", "Sul", "Leste"]\nprint(rotas[0])',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Mostre o primeiro item de setores usando índice e print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Posição inicial lida! Energia atual: {energia}.",
            "dicas": [
                "O primeiro elemento fica em setores[0].",
                "Use colchetes [] após o nome da lista.",
            ],
        },
        {
            "titulo": "Comparar início e fim com [-1]",
            "objetivo": "Use print() para exibir pelo menos dois itens de setores, incluindo o último com [-1].",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Índices negativos contam a partir do final da lista: setores[-1] pega sempre o último elemento.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O painel precisa conferir tanto a ponta inicial quanto a ponta final da lista setores.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'rotas = ["Norte", "Sul", "Leste"]\nprint(rotas[0])\nprint(rotas[-1])',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Exiba dois itens de setores em linhas separadas com print(), usando índices como [0] e [-1].",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Extremos da lista verificados! Energia atual: {energia}.",
            "dicas": [
                "Use setores[-1] para acessar o último item sem precisar contar o tamanho.",
                "Chame print() ao menos duas vezes.",
            ],
        },
    ],
}