# -*- coding: utf-8 -*-
"""Fase 157 — Cidade 05 | Conceito: calcular diferença com if e subtração (-)."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    dif = env.get("diferenca_setor5")
    if tem_sub and tem_if and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 10:
        return None
    if not (tem_sub and tem_if):
        return "Use if e subtração (-) para calcular diferenca_setor5."
    return "A variável diferenca_setor5 deve ser >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 157,
    "titulo": "Diferença Condicional (-)",
    "conceito_logica": "Cálculo condicional de diferença entre leituras com if e -",
    "boas_vindas_aria": "Na Fase 157 você testa uma condição com if e calcula diferenca_setor5 usando subtração.",
    "missoes": [
        {
            "titulo": "Calcular diferenca_setor5 >= 10 com if e -",
            "objetivo": "Use if e - para obter diferenca_setor5 >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Diferença condicional",
                    "paragrafos": [
                        "Combinar if com subtração permite calcular a diferença apenas quando o critério de comparação é atendido.",
                        "Confira se o resultado final atinge pelo menos 10.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina leituras, use if e - e deixe diferenca_setor5 >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use if e -."],
                ["Resultado", "diferenca_setor5 >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Diferença condicional calculada! Energia atual: {energia}.",
            "dicas": [
                "Crie a = 50 e b = 30.",
                "Use if a > b: diferenca_setor5 = a - b.",
                "50 - 30 resulta em 20 (>= 10).",
            ],
        }
    ],
}