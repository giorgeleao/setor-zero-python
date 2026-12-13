# -*- coding: utf-8 -*-
"""Fase 141 — Cidade 03 | Conceito: média aritmética simples entre dois valores."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_add = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Add) for no in ast.walk(arvore))
    tem_div = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Div) for no in ast.walk(arvore))
    media = env.get("media_sinal")
    if tem_add and tem_div and isinstance(media, (int, float)) and not isinstance(media, bool) and media >= 15:
        return None
    if not (tem_add and tem_div):
        return "Use soma (+) e divisão (/) para calcular media_sinal."
    return "A variável media_sinal deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 141,
    "titulo": "Média de Dois Sinais",
    "conceito_logica": "Cálculo de média aritmética simples com soma e divisão",
    "boas_vindas_aria": "Na Fase 141 você calcula a média entre duas leituras da Cidade 03.",
    "missoes": [
        {
            "titulo": "Calcular media_sinal >= 15",
            "objetivo": "Use + e / para obter media_sinal >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Média simples",
                    "paragrafos": [
                        "Para calcular a média de dois números, somamos os dois e dividimos por 2.",
                        "Lembre-se dos parênteses: (a + b) / 2 garante que a soma ocorra antes da divisão.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores e calcule media_sinal = (a + b) / 2 com resultado >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Use + e /."],
                ["Resultado", "media_sinal >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Média calculada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Crie a = 20 e b = 30.",
                "Calcule media_sinal = (a + b) / 2.",
                "(20 + 30) / 2 resulta em 25 (>= 15).",
            ],
        }
    ],
}