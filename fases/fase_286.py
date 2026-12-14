# -*- coding: utf-8 -*-
"""Fase 286 — Cidade 06 | Conceito: subtração entre valores com piso >= 18."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    dif = env.get("diferenca_meta6")
    if tem_sub and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 18:
        return None
    if not tem_sub:
        return "Use subtração (-) para calcular diferenca_meta6."
    return "A variável diferenca_meta6 deve ser >= 18."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 286,
    "titulo": "Diferença Com Piso 18 (-)",
    "conceito_logica": "Subtração entre dois valores com validação de resultado >= 18",
    "boas_vindas_aria": "Na Fase 286 você calcula diferenca_meta6 usando subtração (-) com resultado >= 18.",
    "missoes": [
        {
            "titulo": "Calcular diferenca_meta6 >= 18 com -",
            "objetivo": "Use subtração (-) para obter diferenca_meta6 >= 18.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Piso de diferença em 18",
                    "paragrafos": [
                        "Subtrair dois valores mede a folga disponível; garantir >= 18 assegura margem ampla na Cidade 06.",
                        "Confira se diferenca_meta6 chega a pelo menos 18.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores e calcule diferenca_meta6 com - resultando em >= 18.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operação", "Use subtração (-)."],
                ["Resultado", "diferenca_meta6 >= 18."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Diferença com piso 18 calculada! Energia atual: {energia}.",
            "dicas": [
                "Crie pico = 60 e base = 35.",
                "Calcule diferenca_meta6 = pico - base.",
                "60 - 35 resulta em 25 (>= 18).",
            ],
        }
    ],
}