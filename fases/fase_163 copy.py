# -*- coding: utf-8 -*-
"""Fase 163 — Calcular lotes completos (//) e sobras (%) na distribuição."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "unidades": 47, "tamanho_lote": 10}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule os lotes completos com unidades // tamanho_lote e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "unidades": 47, "tamanho_lote": 10}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule as unidades restantes com unidades % tamanho_lote e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 163,
    "titulo": "Lotes e Sobras",
    "conceito_logica": "Usar divisão inteira (//) para grupos completos e resto (%) para sobras",
    "boas_vindas_aria": "Fase 163: // diz quantos lotes fechados cabem; % mostra o que sobra fora do lote.",
    "missoes": [
        {
            "titulo": "Calcular lotes completos com //",
            "objetivo": "Use print(unidades // tamanho_lote) para exibir o total de lotes inteiros.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador // faz divisão inteira, descartando casas decimais e mostrando quantos grupos cabem."]},
                {"titulo": "História e contexto", "paragrafos": ["Com unidades = 47 e tamanho_lote = 10, calcule quantos lotes completos se formam."]},
                {"titulo": "Exemplo neutro", "exemplo": "total = 23\ncapa = 5\nprint(total // capa)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba unidades // tamanho_lote usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Lotes completos calculados! Energia atual: {energia}.",
            "dicas": ["Escreva print(unidades // tamanho_lote)."],
        },
        {
            "titulo": "Calcular unidades restantes com %",
            "objetivo": "Use print(unidades % tamanho_lote) para exibir a sobra após formar os lotes.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador % devolve o resto da divisão inteira, indicando quantos itens sobram."]},
                {"titulo": "História e contexto", "paragrafos": ["Descubra quantas unidades ficam de fora após montar os lotes de 10."]},
                {"titulo": "Exemplo neutro", "exemplo": "total = 23\ncapa = 5\nprint(total % capa)"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba unidades % tamanho_lote usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Sobra após divisão em lotes calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(unidades % tamanho_lote)."],
        },
    ],
}
