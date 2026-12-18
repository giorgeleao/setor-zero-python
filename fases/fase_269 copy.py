# -*- coding: utf-8 -*-
"""Fase 269 — Cidade 06 | Conceito: expressão aritmética combinando +, - e /."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    ops = {type(no.op) for no in ast.walk(arvore) if isinstance(no, ast.BinOp)}
    tem_tres = (ast.Add in ops) and (ast.Sub in ops) and (ast.Div in ops)
    res = env.get("calculo_misto6")
    if tem_tres and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 15:
        return None
    if not tem_tres:
        return "Combine +, - e / na mesma expressão para calcular calculo_misto6."
    return "A variável calculo_misto6 deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 269,
    "titulo": "Expressão Mista (+, - e /)",
    "conceito_logica": "Combinação de adição, subtração e divisão em expressão numérica",
    "boas_vindas_aria": "Na Fase 269 você combina +, - e / para calcular calculo_misto6 na Cidade 06.",
    "missoes": [
        {
            "titulo": "Calcular calculo_misto6 >= 15 com +, - e /",
            "objetivo": "Use +, - e / no código e deixe calculo_misto6 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: +, - e / combinados",
                    "paragrafos": [
                        "Combinar soma, subtração e divisão permite calcular proporções ajustadas em uma única fórmula.",
                        "Confira se o resultado final fica >= 15.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use +, - e / para calcular calculo_misto6 com valor >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Use +, - e /."],
                ["Resultado", "calculo_misto6 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Expressão mista calculada! Energia atual: {energia}.",
            "dicas": [
                "Experimente calculo_misto6 = (50 - 10) / 2 + 5.",
                "(50 - 10) / 2 = 20 e 20 + 5 = 25 (>= 15).",
                "Confira o nome da variável: calculo_misto6.",
            ],
        }
    ],
}