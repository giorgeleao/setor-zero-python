# -*- coding: utf-8 -*-
"""Fase 105 — Cidade 03: Núcleo Violeta | Conceito: range() decrescente com passo negativo."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_range_3 = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id == "range"
        and len(no.args) == 3
        for no in ast.walk(arvore)
    )
    soma = env.get("soma_reversa")
    if tem_for and tem_range_3 and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 10:
        return None
    if not (tem_for and tem_range_3):
        return "Use for com range(inicio, fim, passo) usando um passo negativo (ex.: -1 ou -2)."
    return "Faça soma_reversa chegar a pelo menos 10 durante a contagem regressiva."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 105,
    "titulo": "Contagem Reversa com range()",
    "conceito_logica": "Laço for decrescente com passo negativo em range()",
    "boas_vindas_aria": "Na Fase 105 você faz o range() andar para trás usando um passo negativo.",
    "missoes": [
        {
            "titulo": "Somar em ordem decrescente com range()",
            "objetivo": "Use for com range() decrescente e deixe soma_reversa >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Passo negativo em range()",
                    "paragrafos": [
                        "Quando o terceiro argumento de range() é negativo (como -1 ou -2), a contagem vai do maior para o menor.",
                        "Lembre-se de colocar o número inicial maior que o número final.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_reversa = 0, use for com range() decrescente e acumule >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for com range(a, b, c)."],
                ["Meta", "soma_reversa >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Contagem reversa concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_reversa = 0.",
                "Use for k in range(10, 0, -2): e faça soma_reversa += k.",
                "10 + 8 + 6 + 4 + 2 resulta em 30.",
            ],
        }
    ],
}