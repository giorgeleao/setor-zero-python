# -*- coding: utf-8 -*-
"""Fase 232 — Cidade 05 | Conceito: subtração entre duas expressões com parênteses."""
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
    dif = env.get("variacao_expressao5")
    if tem_sub_expr and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 12:
        return None
    if not tem_sub_expr:
        return "Subtraia (-) duas expressões aritméticas para calcular variacao_expressao5."
    return "A variável variacao_expressao5 deve ser >= 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 232,
    "titulo": "Diferença Entre Expressões (-)",
    "conceito_logica": "Subtrair o resultado de duas expressões aritméticas",
    "boas_vindas_aria": "Na Fase 232 você calcula variacao_expressao5 subtraindo duas expressões aritméticas.",
    "missoes": [
        {
            "titulo": "Calcular variacao_expressao5 >= 12",
            "objetivo": "Subtraia duas expressões e deixe variacao_expressao5 >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Subtração de expressões",
                    "paragrafos": [
                        "Você pode subtrair o resultado de uma conta do resultado de outra — por exemplo, (10 * 4) - (5 * 2).",
                        "Parênteses ajudam a deixar cada parcela bem definida.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule variacao_expressao5 subtraindo duas expressões com resultado >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Expressão", "Subtraia (-) duas expressões aritméticas."],
                ["Resultado", "variacao_expressao5 >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Diferença entre expressões calculada! Energia atual: {energia}.",
            "dicas": [
                "Experimente variacao_expressao5 = (10 * 3) - (4 * 2).",
                "30 - 8 resulta em 22 (>= 12).",
                "Confira o nome da variável: variacao_expressao5.",
            ],
        }
    ],
}