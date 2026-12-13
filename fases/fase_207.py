# -*- coding: utf-8 -*-
"""Fase 207 — Cidade 05 | Conceito: cálculo de fração percentual com * e /."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    tem_div = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Div) for no in ast.walk(arvore))
    parte = env.get("parte_percentual7")
    if tem_mult and tem_div and isinstance(parte, (int, float)) and not isinstance(parte, bool) and parte >= 15:
        return None
    if not (tem_mult and tem_div):
        return "Use multiplicação (*) e divisão (/) para calcular parte_percentual7."
    return "A variável parte_percentual7 deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 207,
    "titulo": "Cálculo Percentual (* e /)",
    "conceito_logica": "Calcular parcela percentual multiplicando pelo percentual e dividindo por 100",
    "boas_vindas_aria": "Na Fase 207 você calcula parte_percentual7 multiplicando um valor e dividindo por 100.",
    "missoes": [
        {
            "titulo": "Calcular parte_percentual7 >= 15",
            "objetivo": "Use * e / para obter parte_percentual7 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Porcentagem em código",
                    "paragrafos": [
                        "Para calcular uma porcentagem de um total, multiplicamos o total pelo percentual e dividimos por 100.",
                        "Por exemplo, 25% de 80 é (80 * 25) / 100 = 20.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina total e percentual e calcule parte_percentual7 com resultado >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operações", "Use * e /."],
                ["Resultado", "parte_percentual7 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Cálculo percentual concluído! Energia atual: {energia}.",
            "dicas": [
                "Defina total = 100 e percentual = 20.",
                "Calcule parte_percentual7 = (total * percentual) / 100.",
                "(100 * 20) / 100 resulta em 20 (>= 15).",
            ],
        }
    ],
}