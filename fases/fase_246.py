# -*- coding: utf-8 -*-
"""Fase 246 — Cidade 05 | Conceito: diferença entre leituras com piso >= 15."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    dif = env.get("diferenca_meta5")
    if tem_sub and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 15:
        return None
    if not tem_sub:
        return "Use subtração (-) para calcular diferenca_meta5."
    return "A variável diferenca_meta5 deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 246,
    "titulo": "Diferença Com Piso 15 (-)",
    "conceito_logica": "Subtração entre valores com meta mínima de 15",
    "boas_vindas_aria": "Na Fase 246 você calcula diferenca_meta5 usando subtração (-) com resultado >= 15.",
    "missoes": [
        {
            "titulo": "Calcular diferenca_meta5 >= 15 com -",
            "objetivo": "Use subtração (-) para obter diferenca_meta5 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Diferença mínima",
                    "paragrafos": [
                        "Subtrair dois valores mede a distância entre eles; garantir >= 15 assegura uma folga mínima.",
                        "Confira se diferenca_meta5 atinge pelo menos 15.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores e calcule diferenca_meta5 com - resultando em >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operação", "Use subtração (-)."],
                ["Resultado", "diferenca_meta5 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Diferença com piso 15 calculada! Energia atual: {energia}.",
            "dicas": [
                "Crie alto = 50 e baixo = 28.",
                "Calcule diferenca_meta5 = alto - baixo.",
                "50 - 28 resulta em 22 (>= 15).",
            ],
        }
    ],
}