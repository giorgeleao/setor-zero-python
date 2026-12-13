# -*- coding: utf-8 -*-
"""Fase 68 — Cidade 02: Malha Conectada | Conceito: cálculo de média aritmética."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_div = any(
        isinstance(no, ast.BinOp) and isinstance(no.op, (ast.Div, ast.FloorDiv))
        for no in ast.walk(arvore)
    )
    media = env.get("media_sinal")
    if tem_div and isinstance(media, (int, float)) and not isinstance(media, bool) and media >= 10:
        return None
    if not tem_div:
        return "Calcule a média dividindo a soma total pela quantidade de valores (/ ou //)."
    return "A variável media_sinal precisa existir e ser >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 68,
    "titulo": "Média de Sinal da Malha",
    "conceito_logica": "Média aritmética (soma / quantidade)",
    "boas_vindas_aria": "Na Fase 68 você calcula a média de valores somando os itens e dividindo pela quantidade.",
    "missoes": [
        {
            "titulo": "Calcular media_sinal",
            "objetivo": "Use divisão para calcular media_sinal com valor >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Média",
                    "paragrafos": [
                        "A média resume vários valores em um único número representativo: total dividido pela quantidade.",
                        "Lembre-se de usar parênteses se somar vários termos antes de dividir.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule a soma e divida pela quantidade, guardando o resultado em media_sinal (>= 10).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Divisão", "Use / ou // para obter a média."],
                ["Resultado", "media_sinal deve ser >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Média de sinal calculada! Energia atual: {energia}.",
            "dicas": [
                "Some valores, por exemplo soma = 20 + 30 e qtd = 2.",
                "Calcule media_sinal = soma / qtd.",
                "Confira se media_sinal fica >= 10.",
            ],
        }
    ],
}