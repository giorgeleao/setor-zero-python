# -*- coding: utf-8 -*-
"""Fase 237 — Ordenar listas em ordem decrescente com reverse=True."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "pontuacoes": [40, 95, 60, 85]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene pontuacoes em ordem decrescente com sorted(pontuacoes, reverse=True) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "pontuacoes": [40, 95, 60, 85]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba os dois maiores valores com sorted(pontuacoes, reverse=True)[:2] e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 237,
    "titulo": "Ranking Decrescente",
    "conceito_logica": "Ordenar do maior para o menor com sorted(..., reverse=True) e fatiar o topo",
    "boas_vindas_aria": "Fase 237: reverse=True coloca os maiores valores na frente para destacar o topo do ranking.",
    "missoes": [
        {
            "titulo": "Ordenar pontuacoes do maior para o menor com reverse=True",
            "objetivo": "Use print(sorted(pontuacoes, reverse=True)) para exibir a lista decrescente.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar reverse=True para sorted() ordena os valores em ordem decrescente sem alterar a lista original."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene pontuacoes = [40, 95, 60, 85] da maior para a menor."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [12, 30, 5]\nprint(sorted(xs, reverse=True))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(pontuacoes, reverse=True) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista ordenada em ordem decrescente! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(pontuacoes, reverse=True))."],
        },
        {
            "titulo": "Exibir os 2 maiores valores com sorted(pontuacoes, reverse=True)[:2]",
            "objetivo": "Use print(sorted(pontuacoes, reverse=True)[:2]) para exibir o top 2.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Fatiar [:2] após ordenar com reverse=True extrai os dois maiores valores."]},
                {"titulo": "História e contexto", "paragrafos": ["Mostre os 2 maiores valores de pontuacoes."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [12, 30, 5, 22]\nprint(sorted(xs, reverse=True)[:2])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(pontuacoes, reverse=True)[:2] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Top 2 de pontuações exibido! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(pontuacoes, reverse=True)[:2])."],
        },
    ],
}
