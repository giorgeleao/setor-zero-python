# -*- coding: utf-8 -*-
"""Fase 457 — Classificar setores por score decrescente com sorted()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Alfa", "score": 72},
            {"nome": "Omega", "score": 98},
            {"nome": "Beta", "score": 84},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Ordene por score decrescente e exiba [s['nome'] for s in ord] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "setores": [
            {"nome": "Alfa", "score": 72},
            {"nome": "Omega", "score": 98},
            {"nome": "Beta", "score": 84},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba max(setores, key=lambda s: s['score'])['nome'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 457,
    "titulo": "Ranking de Setores",
    "conceito_logica": "Ordenar dicionários por campo numérico decrescente e extrair líder",
    "boas_vindas_aria": "Fase 457: o ranking coloca o setor de maior score no topo da Cidade 10.",
    "missoes": [
        {
            "titulo": "Ordenar setores do maior para o menor score e exibir nomes",
            "objetivo": "Use ord = sorted(setores, key=lambda s: s[\"score\"], reverse=True) e exiba print([s[\"nome\"] for s in ord]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar key=lambda s: s[\"score\"] com reverse=True ordena do maior para o menor."]},
                {"titulo": "História e contexto", "paragrafos": ["Ordene setores por score decrescente."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"n": "A", "v": 10}, {"n": "B", "v": 30}]\nord = sorted(ls, key=lambda x: x["v"], reverse=True)\nprint([x["n"] for x in ord])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Ordene setores por score (reverse=True) e exiba os nomes com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ranking decrescente exibido! Energia atual: {energia}.",
            "dicas": ["Use ord = sorted(setores, key=lambda s: s[\"score\"], reverse=True) e chame print([s[\"nome\"] for s in ord])."],
        },
        {
            "titulo": "Exibir diretamente o nome do setor líder com max()",
            "objetivo": "Use print(max(setores, key=lambda s: s[\"score\"])[\"nome\"]) para exibir o líder.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar max() com key=lambda extrai o registro líder sem ordenar toda a lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Identifique o setor com maior score."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ls = [{"n": "A", "v": 10}, {"n": "B", "v": 30}]\nprint(max(ls, key=lambda x: x["v"])["n"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba max(setores, key=lambda s: s[\"score\"])[\"nome\"] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Líder da Cidade 10 identificado! Energia atual: {energia}.",
            "dicas": ["Escreva print(max(setores, key=lambda s: s[\"score\"])[\"nome\"])."],
        },
    ],
}
