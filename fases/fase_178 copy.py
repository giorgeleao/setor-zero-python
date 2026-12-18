# -*- coding: utf-8 -*-
"""Fase 178 — Lidar com listas vazias sem erro em lógica condicional."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": []}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Verifique se leituras está vazia ('not leituras' ou 'len(leituras) == 0') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "leituras": []}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule média segura (sum(leituras) / len(leituras) if leituras else 0) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 178,
    "titulo": "Lista Vazia Segura",
    "conceito_logica": "Detectar sequências vazias e evitar divisão por zero com condição ternária",
    "boas_vindas_aria": "Fase 178: em Python, uma lista vazia avalia como falsa (not lista) e dividir por len() sem checar gera ZeroDivisionError.",
    "missoes": [
        {
            "titulo": "Verificar se leituras está vazia com not leituras",
            "objetivo": "Use print(not leituras) para exibir True quando a lista estiver vazia.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma lista vazia [] tem valor lógico False, então not leituras retorna True quando não há itens."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista leituras chegou vazia ([]). Verifique essa condição."]},
                {"titulo": "Exemplo neutro", "exemplo": "fila = []\nprint(not fila)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba not leituras usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lista vazia detectada com segurança! Energia atual: {energia}.",
            "dicas": ["Escreva print(not leituras)."],
        },
        {
            "titulo": "Calcular média segura evitando divisão por zero",
            "objetivo": "Use print(sum(leituras) / len(leituras) if leituras else 0) para exibir a média segura.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Checar if leituras antes de dividir por len(leituras) evita ZeroDivisionError quando a lista está vazia."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a média de leituras retornando 0 caso não haja elementos."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = []\nprint(sum(vals) / len(vals) if vals else 0)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(leituras) / len(leituras) if leituras else 0 com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Média segura calculada sem erro! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(leituras) / len(leituras) if leituras else 0)."],
        },
    ],
}
