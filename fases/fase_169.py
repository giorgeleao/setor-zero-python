# -*- coding: utf-8 -*-
"""Fase 169 — Cidade 05 | Conceito: média ponderada simples com pesos."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    tem_div = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Div) for no in ast.walk(arvore))
    media = env.get("media_ponderada")
    if tem_mult and tem_div and isinstance(media, (int, float)) and not isinstance(media, bool) and media >= 15:
        return None
    if not (tem_mult and tem_div):
        return "Use multiplicação (*) e divisão (/) para calcular media_ponderada."
    return "A variável media_ponderada deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 169,
    "titulo": "Média Ponderada com Pesos",
    "conceito_logica": "Cálculo de média ponderada dividindo soma ponderada pela soma dos pesos",
    "boas_vindas_aria": "Na Fase 169 você calcula media_ponderada multiplicando cada valor pelo peso e dividindo pela soma dos pesos.",
    "missoes": [
        {
            "titulo": "Calcular media_ponderada >= 15",
            "objetivo": "Use * e / para calcular media_ponderada >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Média ponderada",
                    "paragrafos": [
                        "Na média ponderada, cada nota ou leitura é multiplicada por seu peso, e o total é dividido pela soma dos pesos.",
                        "Use parênteses para deixar a soma de cima e a soma de baixo bem claras.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina valores e pesos e calcule media_ponderada com resultado >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Use * e /."],
                ["Resultado", "media_ponderada >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Média ponderada calculada! Energia atual: {energia}.",
            "dicas": [
                "Defina v1 = 20, p1 = 2, v2 = 10, p2 = 1.",
                "Calcule media_ponderada = (v1 * p1 + v2 * p2) / (p1 + p2).",
                "(40 + 10) / 3 resulta em cerca de 16.67 (>= 15).",
            ],
        }
    ],
}