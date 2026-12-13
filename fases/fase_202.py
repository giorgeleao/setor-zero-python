# -*- coding: utf-8 -*-
"""Fase 202 — Cidade 05 | Conceito: operador de potência (**) para elevar valores."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_pow = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Pow) for no in ast.walk(arvore))
    pot = env.get("potencia_setor7")
    if tem_pow and isinstance(pot, (int, float)) and not isinstance(pot, bool) and pot >= 16:
        return None
    if not tem_pow:
        return "Use o operador de potência (**) para calcular potencia_setor7."
    return "A variável potencia_setor7 deve ser >= 16."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 202,
    "titulo": "Cálculo com Potência (**)",
    "conceito_logica": "Exponenciação numérica usando o operador **",
    "boas_vindas_aria": "Na Fase 202 você usa o operador ** para elevar um valor e calcular potencia_setor7.",
    "missoes": [
        {
            "titulo": "Calcular potencia_setor7 >= 16 usando **",
            "objetivo": "Use ** e deixe potencia_setor7 >= 16.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Operador **",
                    "paragrafos": [
                        "Em Python, ** eleva um número a uma potência — por exemplo, 4 ** 2 resulta em 16.",
                        "É útil para cálculos quadráticos, cúbicos e escalas exponenciais simples.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule potencia_setor7 usando ** com valor maior ou igual a 16.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use **."],
                ["Resultado", "potencia_setor7 >= 16."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Potência calculada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Experimente potencia_setor7 = 5 ** 2.",
                "5 ** 2 resulta em 25 (>= 16).",
                "Confira o nome da variável: potencia_setor7.",
            ],
        }
    ],
}