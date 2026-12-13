# -*- coding: utf-8 -*-
"""Fase 186 — Cidade 06 | Conceito: expressão aritmética combinando +, - e *."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    ops = {type(no.op) for no in ast.walk(arvore) if isinstance(no, ast.BinOp)}
    tem_tres = (ast.Add in ops) and (ast.Sub in ops) and (ast.Mult in ops)
    res = env.get("formula_setor6")
    if tem_tres and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_tres:
        return "Combine +, - e * na mesma expressão para calcular formula_setor6."
    return "A variável formula_setor6 deve ser >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 186,
    "titulo": "Fórmula Combinada (+, - e *)",
    "conceito_logica": "Combinação de soma, subtração e multiplicação em expressão",
    "boas_vindas_aria": "Na Fase 186 você combina +, - e * para calcular formula_setor6.",
    "missoes": [
        {
            "titulo": "Calcular formula_setor6 >= 20 com +, - e *",
            "objetivo": "Use +, - e * no código e deixe formula_setor6 >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Expressão mista",
                    "paragrafos": [
                        "Combinar soma, subtração e multiplicação permite modelar ajustes, descontos e ganhos em uma fórmula.",
                        "Verifique o resultado final para garantir que fique >= 20.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Use +, - e * para calcular formula_setor6 com valor >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Use +, - e *."],
                ["Resultado", "formula_setor6 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Fórmula combinada calculada! Energia atual: {energia}.",
            "dicas": [
                "Experimente formula_setor6 = 10 + 4 * 5 - 2.",
                "4 * 5 = 20, depois + 10 = 30, depois - 2 = 28 (>= 20).",
                "Confira o nome da variável: formula_setor6.",
            ],
        }
    ],
}