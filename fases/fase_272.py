# -*- coding: utf-8 -*-
"""Fase 272 — Identificar elementos exclusivos com diferença de conjuntos (-)."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "esperados": {"A", "B", "C", "D"},
        "recebidos": {"A", "C"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(esperados - recebidos) com print() para mostrar os itens pendentes."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "esperados": {"A", "B", "C", "D"},
        "recebidos": {"A", "C"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(esperados - recebidos) com print() para mostrar quantos itens faltam."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 272,
    "titulo": "Pendências por Diferença",
    "conceito_logica": "Detectar itens ausentes usando diferença de conjuntos (esperados - recebidos)",
    "boas_vindas_aria": "Fase 272: esperados - recebidos revela exatamente o que ainda não chegou.",
    "missoes": [
        {
            "titulo": "Listar itens pendentes com sorted(esperados - recebidos)",
            "objetivo": "Use print(sorted(esperados - recebidos)) para exibir os itens que faltam.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A diferença esperados - recebidos retorna os elementos de esperados que não estão em recebidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Compare esperados = {\"A\", \"B\", \"C\", \"D\"} com recebidos = {\"A\", \"C\"}."]},
                {"titulo": "Exemplo neutro", "exemplo": 'exp = {"X", "Y", "Z"}\nrec = {"X"}\nprint(sorted(exp - rec))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(esperados - recebidos) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Itens pendentes listados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(esperados - recebidos))."],
        },
        {
            "titulo": "Contar quantos itens faltam com len(esperados - recebidos)",
            "objetivo": "Use print(len(esperados - recebidos)) para exibir a quantidade de pendências.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre esperados - recebidos informa o número exato de pendências."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos itens ainda não foram recebidos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'exp = {"X", "Y", "Z"}\nrec = {"X"}\nprint(len(exp - rec))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(esperados - recebidos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Quantidade de pendências exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(esperados - recebidos))."],
        },
    ],
}
