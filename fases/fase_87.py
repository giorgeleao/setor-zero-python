# -*- coding: utf-8 -*-
"""Fase 87 — Percorrer listas em saltos de tamanho fixo com range(0, len, passo)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "dados": [1, 2, 3, 4, 5, 6]}


def _ver_m1(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Use for i in range(0, len(dados), 2): para fatiar lotes dados[i:i+2] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "dados": [1, 2, 3, 4, 5, 6]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule e exiba a soma de cada lote ou o total com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 87,
    "titulo": "Fatiamento em Lotes",
    "conceito_logica": "Dividir listas em blocos de tamanho fixo usando range(0, len(lista), passo)",
    "boas_vindas_aria": "Fase 87: combinar range com passo e fatiamento [i:i+k] divide listas em blocos.",
    "missoes": [
        {
            "titulo": "Exibir blocos de 2 itens em dados",
            "objetivo": "Use for i in range(0, len(dados), 2): e imprima dados[i:i+2] com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Avançar i de 2 em 2 com range(0, len(lista), 2) permite pegar fatias lista[i:i+2] em blocos."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista dados tem [1, 2, 3, 4, 5, 6]. Agrupe em pares."]},
                {"titulo": "Exemplo neutro", "exemplo": "arr = [10, 20, 30, 40]\nfor i in range(0, len(arr), 2):\n    print(arr[i:i+2])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Percorra dados com passo 2 e exiba cada fatia dados[i:i+2] com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Blocos de dados exibidos! Energia atual: {energia}.",
            "dicas": ["Use range(0, len(dados), 2) e imprima dados[i:i+2]."],
        },
        {
            "titulo": "Exibir soma de cada par de dados",
            "objetivo": "Use for i in range(0, len(dados), 2): e imprima sum(dados[i:i+2]) com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar sum() sobre cada fatia lista[i:i+2] calcula o subtotal de cada bloco."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma de cada par de elementos de dados."]},
                {"titulo": "Exemplo neutro", "exemplo": "arr = [2, 4, 6, 8]\nfor i in range(0, len(arr), 2):\n    print(sum(arr[i:i+2]))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Some cada fatia de tamanho 2 de dados e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Subtotais por bloco calculados! Energia atual: {energia}.",
            "dicas": ["Envolva dados[i:i+2] com sum(...) dentro de print()."],
        },
    ],
}