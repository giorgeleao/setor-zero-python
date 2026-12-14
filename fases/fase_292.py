# -*- coding: utf-8 -*-
"""Fase 292 — Cidade 06 | Conceito: subtração entre valores com piso >= 20."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    dif = env.get("margem_fecho6")
    if tem_sub and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 20:
        return None
    if not tem_sub:
        return "Use subtração (-) para calcular margem_fecho6."
    return "A variável margem_fecho6 deve ser >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 292,
    "titulo": "Margem Com Piso 20 no Setor 6",
    "conceito_logica": "Subtração entre dois valores com validação de resultado >= 20",
    "boas_vindas_aria": "Na Fase 292 você calcula margem_fecho6 usando subtração (-) com resultado >= 20.",
    "missoes": [
        {
            "titulo": "Calcular margem_fecho6 >= 20 com -",
            "objetivo": "Use subtração (-) para obter margem_fecho6 >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Margem mínima de 20",
                    "paragrafos": [
                        "Subtrair dois valores mede a folga final do setor; garantir >= 20 assegura estabilidade no fechamento.",
                        "Confira se margem_fecho6 atinge pelo menos 20.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores e calcule margem_fecho6 com - resultando em >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operação", "Use subtração (-)."],
                ["Resultado", "margem_fecho6 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Margem com piso 20 calculada! Energia atual: {energia}.",
            "dicas": [
                "Crie total_setor = 70 e perda = 42.",
                "Calcule margem_fecho6 = total_setor - perda.",
                "70 - 42 resulta em 28 (>= 20).",
            ],
        }
    ],
}