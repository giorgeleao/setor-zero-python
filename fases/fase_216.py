# -*- coding: utf-8 -*-
"""Fase 216 — Cidade 05 | Conceito: subtração entre leituras com piso mínimo."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    dif = env.get("diferenca_setor7")
    if tem_sub and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 14:
        return None
    if not tem_sub:
        return "Use subtração (-) para calcular diferenca_setor7."
    return "A variável diferenca_setor7 deve ser >= 14."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 216,
    "titulo": "Diferença na Cidade 05 (-)",
    "conceito_logica": "Subtração entre dois valores numéricos com meta mínima",
    "boas_vindas_aria": "Na Fase 216 você calcula diferenca_setor7 usando subtração (-) entre duas leituras.",
    "missoes": [
        {
            "titulo": "Calcular diferenca_setor7 >= 14 com -",
            "objetivo": "Use subtração (-) para obter diferenca_setor7 >= 14.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Diferença com meta",
                    "paragrafos": [
                        "Subtrair uma leitura da outra mede a variação entre dois pontos.",
                        "Garanta que o resultado fique maior ou igual a 14.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores e calcule diferenca_setor7 com - resultando em >= 14.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operação", "Use subtração (-)."],
                ["Resultado", "diferenca_setor7 >= 14."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Diferença na Cidade 05 calculada! Energia atual: {energia}.",
            "dicas": [
                "Crie pico = 40 e base = 22.",
                "Calcule diferenca_setor7 = pico - base.",
                "40 - 22 resulta em 18 (>= 14).",
            ],
        }
    ],
}