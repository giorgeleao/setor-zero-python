# -*- coding: utf-8 -*-
"""Fase 276 — Cidade 06 | Conceito: subtração entre duas expressões na Cidade 06."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub_expr = any(
        isinstance(no, ast.BinOp)
        and isinstance(no.op, ast.Sub)
        and (isinstance(no.left, ast.BinOp) or isinstance(no.right, ast.BinOp))
        for no in ast.walk(arvore)
    )
    dif = env.get("variacao_expr6")
    if tem_sub_expr and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 14:
        return None
    if not tem_sub_expr:
        return "Subtraia (-) duas expressões aritméticas para calcular variacao_expr6."
    return "A variável variacao_expr6 deve ser >= 14."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 276,
    "titulo": "Diferença Entre Expressões no Setor 6",
    "conceito_logica": "Subtrair o resultado de duas expressões aritméticas na Cidade 06",
    "boas_vindas_aria": "Na Fase 276 você calcula variacao_expr6 subtraindo duas expressões aritméticas.",
    "missoes": [
        {
            "titulo": "Calcular variacao_expr6 >= 14",
            "objetivo": "Subtraia duas expressões e deixe variacao_expr6 >= 14.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Subtração de expressões no Setor 6",
                    "paragrafos": [
                        "Subtrair o resultado de uma conta do resultado de outra ajuda a comparar cenários compostos.",
                        "Use parênteses para deixar cada parcela bem clara.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule variacao_expr6 subtraindo duas expressões com resultado >= 14.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Expressão", "Subtraia (-) duas expressões aritméticas."],
                ["Resultado", "variacao_expr6 >= 14."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Diferença entre expressões calculada! Energia atual: {energia}.",
            "dicas": [
                "Experimente variacao_expr6 = (8 * 4) - (3 * 2).",
                "32 - 6 resulta em 26 (>= 14).",
                "Confira o nome da variável: variacao_expr6.",
            ],
        }
    ],
}