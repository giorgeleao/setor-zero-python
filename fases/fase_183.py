# -*- coding: utf-8 -*-
"""Fase 183 — Localizar o primeiro item que atende a um critério com next()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [15, 40, 85, 92],
        "alvo": 80,
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use next((x for x in leituras if x >= alvo), None) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "leituras": [15, 40, 85, 92],
        "limite_alto": 200,
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use next((x for x in leituras if x >= limite_alto), -1) como fallback seguro e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 183,
    "titulo": "Primeira Ocorrência",
    "conceito_logica": "Usar next(gerador, padrao) para obter o primeiro item válido com fallback",
    "boas_vindas_aria": "Fase 183: next() para na primeira correspondência e devolve o valor padrão se nada atender.",
    "missoes": [
        {
            "titulo": "Achar a primeira leitura >= alvo (80) com next()",
            "objetivo": "Use print(next((x for x in leituras if x >= alvo), None)) para exibir o primeiro match.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A função next() retorna o primeiro elemento produzido pela expressão geradora que atende ao filtro."]},
                {"titulo": "História e contexto", "paragrafos": ["Em leituras = [15, 40, 85, 92], localize o primeiro valor >= alvo = 80."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [4, 12, 25]\nprint(next((n for n in xs if n >= 10), None))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba next((x for x in leituras if x >= alvo), None) com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Primeira leitura acima do alvo encontrada! Energia atual: {energia}.",
            "dicas": ["Escreva print(next((x for x in leituras if x >= alvo), None))."],
        },
        {
            "titulo": "Usar valor padrão -1 em next() quando nenhum item atende",
            "objetivo": "Use print(next((x for x in leituras if x >= limite_alto), -1)) para exibir -1 se não houver match.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar -1 como segundo argumento de next() evita StopIteration quando nenhum item satisfaz a condição."]},
                {"titulo": "História e contexto", "paragrafos": ["Busque um valor >= limite_alto = 200 em leituras e exiba -1 caso não exista."]},
                {"titulo": "Exemplo neutro", "exemplo": "xs = [4, 12, 25]\nprint(next((n for n in xs if n >= 99), -1))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba next((x for x in leituras if x >= limite_alto), -1) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Fallback seguro com next() validado! Energia atual: {energia}.",
            "dicas": ["Escreva print(next((x for x in leituras if x >= limite_alto), -1))."],
        },
    ],
}
