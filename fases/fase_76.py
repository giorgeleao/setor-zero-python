# -*- coding: utf-8 -*-
"""Fase 76 — Cidade 02: Malha Conectada | Conceito: conversão de escala com multiplicação e divisão."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    tem_div = any(isinstance(no, ast.BinOp) and isinstance(no.op, (ast.Div, ast.FloorDiv)) for no in ast.walk(arvore))
    perc = env.get("percentual")
    if tem_mult and tem_div and isinstance(perc, (int, float)) and not isinstance(perc, bool) and perc >= 20:
        return None
    if not (tem_mult and tem_div):
        return "Use multiplicação (*) e divisão (/ ou //) para calcular o percentual."
    return "A variável percentual precisa existir e ter valor >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 76,
    "titulo": "Conversão em Percentual",
    "conceito_logica": "Escala e proporção com multiplicação e divisão",
    "boas_vindas_aria": "Na Fase 76 você converte grandezas em percentual combinando multiplicação e divisão.",
    "missoes": [
        {
            "titulo": "Calcular percentual da malha",
            "objetivo": "Use * e / (ou //) para calcular percentual >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Proporção percentual",
                    "paragrafos": [
                        "Para transformar uma parte de um total em percentual, costumamos multiplicar por 100 e dividir pelo total.",
                        "Ex.: (parte * 100) / total.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule percentual usando * e divisão e garanta percentual >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Use * e / (ou //)."],
                ["Resultado", "percentual deve ser >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Percentual calculado com precisão! Energia atual: {energia}.",
            "dicas": [
                "Use valores como parte = 50 e total = 100.",
                "Calcule percentual = (parte * 100) / total.",
                "Com 50 de 100, o percentual é 50.",
            ],
        }
    ],
}