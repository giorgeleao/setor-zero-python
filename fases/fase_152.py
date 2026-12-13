# -*- coding: utf-8 -*-
"""Fase 152 — Cidade 04 | Conceito: divisão inteira (//) para blocos inteiros."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_floordiv = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.FloorDiv) for no in ast.walk(arvore))
    blocos = env.get("blocos_inteiros")
    if tem_floordiv and isinstance(blocos, int) and not isinstance(blocos, bool) and blocos >= 5:
        return None
    if not tem_floordiv:
        return "Use o operador de divisão inteira (//) para calcular blocos_inteiros."
    return "A variável blocos_inteiros deve ser inteira e >= 5."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 152,
    "titulo": "Blocos Inteiros com //",
    "conceito_logica": "Divisão inteira (//) descartando parte decimal",
    "boas_vindas_aria": "Na Fase 152 você usa // para descobrir quantos blocos inteiros cabem no total.",
    "missoes": [
        {
            "titulo": "Calcular blocos_inteiros >= 5 usando //",
            "objetivo": "Use // e deixe blocos_inteiros como inteiro >= 5.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Divisão inteira (//)",
                    "paragrafos": [
                        "O operador // divide dois números e descarta a parte decimal, mantendo apenas a parte inteira.",
                        "Por exemplo, 27 // 5 resulta em 5 blocos inteiros.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule blocos_inteiros usando // com resultado inteiro >= 5.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Operador", "Use //."],
                ["Resultado", "blocos_inteiros inteiro >= 5."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Blocos inteiros calculados com //! Energia atual: {energia}.",
            "dicas": [
                "Experimente blocos_inteiros = 32 // 5.",
                "32 // 5 resulta em 6 (>= 5).",
                "Não confunda // com /.",
            ],
        }
    ],
}