# -*- coding: utf-8 -*-
"""Fase 34 — Trabalhar com tuplas e desempacotamento de valores."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "coordenada": (12, 48)}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Acesse um valor da tupla coordenada (ex.: coordenada[0]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "coordenada": (12, 48)}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Desempacote coordenada em duas variáveis (ex.: x, y = coordenada) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 34,
    "titulo": "Coordenadas Fixas",
    "conceito_logica": "Ler tuplas e desempacotar valores em múltiplas variáveis",
    "boas_vindas_aria": "Fase 34: tuplas guardam pares ou grupos fixos que podem ser desempacotados em uma linha.",
    "missoes": [
        {
            "titulo": "Ler posição em uma tupla",
            "objetivo": "Exiba coordenada[0] ou coordenada[1] usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Tuplas usam parênteses (...) e funcionam como listas imutáveis, acessadas por índice [0], [1], etc."]},
                {"titulo": "História e contexto", "paragrafos": ["A antena está posicionada em coordenada = (12, 48)."]},
                {"titulo": "Exemplo neutro", "exemplo": "ponto = (5, 9)\nprint(ponto[0])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Mostre um dos eixos de coordenada usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Eixo lido da tupla! Energia atual: {energia}.",
            "dicas": ["Use coordenada[0] ou coordenada[1] dentro de print()."],
        },
        {
            "titulo": "Desempacotar coordenada em x e y",
            "objetivo": "Faça x, y = coordenada e imprima x e y com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O desempacotamento atribui cada item de uma tupla ou lista a uma variável de uma só vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe coordenada em duas variáveis (x e y) para o radar."]},
                {"titulo": "Exemplo neutro", "exemplo": "par = (10, 20)\na, b = par\nprint(a, b)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Desempacote coordenada em x, y e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Coordenadas desempacotadas! Energia atual: {energia}.",
            "dicas": ["Escreva x, y = coordenada e depois print(x, y)."],
        },
    ],
}