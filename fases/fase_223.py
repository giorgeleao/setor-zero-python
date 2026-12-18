# -*- coding: utf-8 -*-
"""Fase 223 — Gerar sequências com passo usando range(inicio, fim, passo)."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "inicio": 10, "fim": 35, "passo": 5}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie list(range(inicio, fim, passo)) e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "inicio": 10, "fim": 35, "passo": 5}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a soma da sequência sum(range(inicio, fim, passo)) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 223,
    "titulo": "Passo de Varredura",
    "conceito_logica": "Gerar progressões aritméticas com range(inicio, fim, passo)",
    "boas_vindas_aria": "Fase 223: o terceiro argumento de range() define o salto entre cada número gerado.",
    "missoes": [
        {
            "titulo": "Gerar lista com list(range(inicio, fim, passo))",
            "objetivo": "Use print(list(range(inicio, fim, passo))) para exibir os valores.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Com range(inicio, fim, passo), cada termo avança de acordo com passo até antes de fim."]},
                {"titulo": "História e contexto", "paragrafos": ["Gere a sequência de inicio = 10 até antes de fim = 35 avançando de passo = 5."]},
                {"titulo": "Exemplo neutro", "exemplo": "print(list(range(2, 10, 2)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba list(range(inicio, fim, passo)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Sequência com passo gerada! Energia atual: {energia}.",
            "dicas": ["Escreva print(list(range(inicio, fim, passo)))."],
        },
        {
            "titulo": "Somar valores de range(inicio, fim, passo) com sum()",
            "objetivo": "Use print(sum(range(inicio, fim, passo))) para exibir a soma.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar range(inicio, fim, passo) diretamente para sum() soma os termos sem precisar criar lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma da sequência gerada por inicio, fim e passo."]},
                {"titulo": "Exemplo neutro", "exemplo": "print(sum(range(2, 10, 2)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(range(inicio, fim, passo)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma da progressão calculada! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(range(inicio, fim, passo)))."],
        },
    ],
}
