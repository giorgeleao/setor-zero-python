# -*- coding: utf-8 -*-
"""Fase 424 — Calcular diferença entre conjuntos com -."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "esperados": {"N1", "N2", "N3"},
        "recebidos": {"N1", "N3"},
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba sorted(esperados - recebidos) com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "esperados": {"N1", "N2", "N3"},
        "recebidos": {"N1", "N3"},
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len(esperados - recebidos) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 424,
    "titulo": "Nodos Pendentes",
    "conceito_logica": "Descobrir itens faltantes usando diferença de conjuntos (-)",
    "boas_vindas_aria": "Fase 424: esperados - recebidos revela quais nodos ainda não responderam.",
    "missoes": [
        {
            "titulo": "Listar nodos pendentes em esperados - recebidos",
            "objetivo": "Use print(sorted(esperados - recebidos)) para exibir os pendentes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador - remove de esperados tudo que já aparece em recebidos."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra quais nodos esperados ainda não foram recebidos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y", "Z"}\nb = {"X"}\nprint(sorted(a - b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sorted(esperados - recebidos) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Nodos pendentes identificados! Energia atual: {energia}.",
            "dicas": ["Escreva print(sorted(esperados - recebidos))."],
        },
        {
            "titulo": "Contar quantos nodos ainda estão pendentes",
            "objetivo": "Use print(len(esperados - recebidos)) para exibir a quantidade.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() sobre esperados - recebidos mede quantas respostas faltam."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe o total de nodos pendentes."]},
                {"titulo": "Exemplo neutro", "exemplo": 'a = {"X", "Y", "Z"}\nb = {"X"}\nprint(len(a - b))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len(esperados - recebidos) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem de pendências exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len(esperados - recebidos))."],
        },
    ],
}
