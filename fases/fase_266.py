# -*- coding: utf-8 -*-
"""Fase 266 — Cidade 06 | Conceito: subtração entre valores com piso >= 12."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    dif = env.get("diferenca_setor6_b")
    if tem_sub and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 12:
        return None
    if not tem_sub:
        return "Use subtração (-) para calcular diferenca_setor6_b."
    return "A variável diferenca_setor6_b deve ser >= 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 266,
    "titulo": "Diferença na Cidade 06 (-)",
    "conceito_logica": "Subtração entre dois valores numéricos com meta >= 12",
    "boas_vindas_aria": "Na Fase 266 você calcula diferenca_setor6_b usando subtração (-) entre duas medições.",
    "missoes": [
        {
            "titulo": "Calcular diferenca_setor6_b >= 12 com -",
            "objetivo": "Use subtração (-) para obter diferenca_setor6_b >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Diferença de medições no Setor 6",
                    "paragrafos": [
                        "Subtrair uma leitura da outra mostra a variação numérica direta entre os dois pontos.",
                        "Garanta que diferenca_setor6_b fique maior ou igual a 12.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores e calcule diferenca_setor6_b com - resultando em >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operação", "Use subtração (-)."],
                ["Resultado", "diferenca_setor6_b >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Diferença calculada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Crie sinal_max = 38 e sinal_min = 20.",
                "Calcule diferenca_setor6_b = sinal_max - sinal_min.",
                "38 - 20 resulta em 18 (>= 12).",
            ],
        }
    ],
}