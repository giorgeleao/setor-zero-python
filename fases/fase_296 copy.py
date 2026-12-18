# -*- coding: utf-8 -*-
"""Fase 296 — Cidade 06 | Conceito: média aritmética de valores na Cidade 06."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_div = any(isinstance(no, ast.BinOp) and isinstance(no.op, (ast.Div, ast.FloorDiv)) for no in ast.walk(arvore))
    media = env.get("media_fecho6")
    if tem_div and isinstance(media, (int, float)) and not isinstance(media, bool) and media >= 15:
        return None
    if not tem_div:
        return "Use divisão (/ ou //) para calcular a média em media_fecho6."
    return "A variável media_fecho6 deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 296,
    "titulo": "Média de Fechamento no Setor 6",
    "conceito_logica": "Cálculo de média aritmética com soma e divisão",
    "boas_vindas_aria": "Na Fase 296 você calcula media_fecho6 dividindo a soma de leituras pela quantidade.",
    "missoes": [
        {
            "titulo": "Calcular media_fecho6 >= 15",
            "objetivo": "Calcule uma média >= 15 usando soma e divisão em media_fecho6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Média simples no Setor 6",
                    "paragrafos": [
                        "Para calcular a média de vários valores, some-os entre parênteses e divida pela quantidade de itens.",
                        "Confira se media_fecho6 fica maior ou igual a 15.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina valores de leitura e calcule media_fecho6 >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operação", "Use divisão (/ ou //)."],
                ["Resultado", "media_fecho6 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Média de fechamento calculada! Energia atual: {energia}.",
            "dicas": [
                "Crie l1 = 20, l2 = 25 e l3 = 30.",
                "Calcule media_fecho6 = (l1 + l2 + l3) / 3.",
                "(20 + 25 + 30) / 3 resulta em 25 (>= 15).",
            ],
        }
    ],
}