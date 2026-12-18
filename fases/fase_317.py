# -*- coding: utf-8 -*-
"""Fase 317 — Calcular soma de produtos pareados com zip() e sum()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "quantidades": [2, 3, 5],
        "precos": [10, 20, 4],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule [q * p for q, p in zip(quantidades, precos)] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "quantidades": [2, 3, 5],
        "precos": [10, 20, 4],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule sum(q * p for q, p in zip(quantidades, precos)) e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 317,
    "titulo": "Subtotal Ponderado",
    "conceito_logica": "Multiplicar pares com zip() e consolidar total com sum()",
    "boas_vindas_aria": "Fase 317: zip(quantidades, precos) calcula cada subtotal e sum() fecha o total.",
    "missoes": [
        {
            "titulo": "Calcular subtotais q * p com zip(quantidades, precos)",
            "objetivo": "Use print([q * p for q, p in zip(quantidades, precos)]) para exibir os subtotais.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A expressão [q * p for q, p in zip(quantidades, precos)] multiplica cada quantidade pelo seu preço."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule os subtotais de quantidades = [2, 3, 5] e precos = [10, 20, 4]."]},
                {"titulo": "Exemplo neutro", "exemplo": "qs = [2, 4]\nps = [5, 3]\nprint([q * p for q, p in zip(qs, ps)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [q * p for q, p in zip(quantidades, precos)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Subtotais calculados! Energia atual: {energia}.",
            "dicas": ["Escreva print([q * p for q, p in zip(quantidades, precos)])."],
        },
        {
            "titulo": "Somar todos os subtotais com sum(q * p ...)",
            "objetivo": "Use print(sum(q * p for q, p in zip(quantidades, precos))) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar a multiplicação pareada diretamente para sum() calcula o valor geral sem lista extra."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule o total geral dos subtotais."]},
                {"titulo": "Exemplo neutro", "exemplo": "qs = [2, 4]\nps = [5, 3]\nprint(sum(q * p for q, p in zip(qs, ps)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(q * p for q, p in zip(quantidades, precos)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total geral dos subtotais calculado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(q * p for q, p in zip(quantidades, precos)))."],
        },
    ],
}
