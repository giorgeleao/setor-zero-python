# -*- coding: utf-8 -*-
"""Fase 128 — Ordenar em ordem decrescente e selecionar os top N itens."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pontuacoes": [45, 92, 68, 88, 53]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene pontuacoes em ordem decrescente com sorted(pontuacoes, reverse=True) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pontuacoes": [45, 92, 68, 88, 53]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os 3 maiores valores de pontuacoes fatiando [:3] após ordenar com reverse=True."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 128,
    "titulo": "Ranking de Pico",
    "conceito_logica": "Ordenar do maior para o menor com reverse=True e fatiar o topo [:N]",
    "boas_vindas_aria": "Fase 128: reverse=True coloca os maiores valores na frente para pegar o top 3.",
    "missoes": [
        {
            "titulo": "Ordenar pontuacoes do maior para o menor",
            "objetivo": "Use print(sorted(pontuacoes, reverse=True)) para exibir em ordem decrescente.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar reverse=True em sorted() ordena do maior para o menor sem alterar a lista original."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene pontuacoes = [45, 92, 68, 88, 53] de forma decrescente."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [12, 40, 25]\nprint(sorted(vals, reverse=True))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene pontuacoes com reverse=True e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ranking decrescente gerado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(pontuacoes, reverse=True))."],
        },
        {
            "titulo": "Exibir os 3 maiores valores com fatiamento [:3]",
            "objetivo": "Ordene com reverse=True e exiba a fatia [:3] usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Após ordenar com reverse=True, fatiar [:3] extrai os três maiores valores."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre apenas os top 3 valores de pontuacoes."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [12, 40, 25, 60]\nord = sorted(vals, reverse=True)\nprint(ord[:3])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene decrescente e imprima a fatia [:3] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Top 3 exibido com clareza! Energia atual: {energia}.",
            "dicas": ["Guarde sorted(pontuacoes, reverse=True) em uma variável e imprima [:3]."],
        },
    ],
}