# -*- coding: utf-8 -*-
"""Fase 53 — Saltar elementos em listas e textos com passo [::passo]."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sequencia": [10, 20, 30, 40, 50, 60]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use fatiamento com passo (ex.: sequencia[::2]) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sequencia": [10, 20, 30, 40, 50, 60]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Inverta sequencia com sequencia[::-1] e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 53,
    "titulo": "Salto de Amostragem",
    "conceito_logica": "Fatiar com passo [::k] e inverter sequências com [::-1]",
    "boas_vindas_aria": "Fase 53: o terceiro número no fatiamento define de quanto em quanto avançamos.",
    "missoes": [
        {
            "titulo": "Pegar itens alternados com [::2]",
            "objetivo": "Use print(sequencia[::2]) para exibir elementos pulando de 2 em 2.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A sintaxe lista[inicio:fim:passo] avança de passo em passo. Com [::2], pegamos os índices 0, 2, 4..."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista sequencia tem [10, 20, 30, 40, 50, 60]. Faça uma amostragem alternada."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [1, 2, 3, 4, 5]\nprint(vals[::2])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sequencia[::2] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Amostragem alternada concluída! Energia atual: {energia}.",
            "dicas": ["Use dois pontos duas vezes dentro dos colchetes: sequencia[::2]."],
        },
        {
            "titulo": "Inverter sequência com [::-1]",
            "objetivo": "Use print(sequencia[::-1]) para exibir a lista de trás para frente.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Usar passo -1 em [::-1] percorre a sequência do fim para o começo."]},
                {"titulo": "História e contexto", "paragrafos": ["Inverta a ordem de sequencia para conferir o histórico recente primeiro."]},
                {"titulo": "Exemplo neutro", "exemplo": "vals = [1, 2, 3]\nprint(vals[::-1])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sequencia[::-1] usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sequência invertida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sequencia[::-1])."],
        },
    ],
}