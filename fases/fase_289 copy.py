# -*- coding: utf-8 -*-
"""Fase 289 — Cidade 06 | Conceito: expressão aritmética combinando *, - e +."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    ops = {type(no.op) for no in ast.walk(arvore) if isinstance(no, ast.BinOp)}
    tem_tres = (ast.Mult in ops) and (ast.Sub in ops) and (ast.Add in ops)
    res = env.get("formula_setor6")
    if tem_tres and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_tres:
        return "Combine *, - e + na mesma expressão para calcular formula_setor6."
    return "A variável formula_setor6 deve ser >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 289,
    "titulo": "Fórmula Combinada (*, - e +)",
    "conceito_logica": "Combinação de multiplicação, subtração e adição em expressão numérica",
    "boas_vindas_aria": "Na Fase 289 você combina *, - e + para calcular formula_setor6 na Cidade 06.",
    "missoes": [
        {
            "titulo": "Calcular formula_setor6 >= 20 com *, - e +",
            "objetivo": "Use *, - e + no código e deixe formula_setor6 >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: *, - e + no Setor 6",
                    "paragrafos": [
                        "Combinar multiplicação, subtração e adição permite calcular pontuações compostas com clareza.",
                        "Confira se o resultado final fica >= 20.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use *, - e + para calcular formula_setor6 com valor >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Use *, - e +."],
                ["Resultado", "formula_setor6 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Fórmula combinada calculada! Energia atual: {energia}.",
            "dicas": [
                "Experimente formula_setor6 = (6 * 5) - 8 + 4.",
                "30 - 8 + 4 resulta em 26 (>= 20).",
                "Confira o nome da variável: formula_setor6.",
            ],
        }
    ],
}