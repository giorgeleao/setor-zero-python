# -*- coding: utf-8 -*-
"""Fase 196 — Cidade 04 | Conceito: calcular diferença entre valores com if e -."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_sub = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    dif = env.get("margem_setor6")
    if tem_sub and tem_if and isinstance(dif, (int, float)) and not isinstance(dif, bool) and dif >= 10:
        return None
    if not (tem_sub and tem_if):
        return "Use if e subtração (-) para calcular margem_setor6."
    return "A variável margem_setor6 deve ser >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 196,
    "titulo": "Margem Entre Valores com if e -",
    "conceito_logica": "Cálculo condicional de margem/diferença com if e subtração (-)",
    "boas_vindas_aria": "Na Fase 196 você verifica uma condição com if e calcula margem_setor6 com subtração.",
    "missoes": [
        {
            "titulo": "Calcular margem_setor6 >= 10 com if e -",
            "objetivo": "Use if e - para obter margem_setor6 >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Margem segura",
                    "paragrafos": [
                        "Calcular a diferença entre o valor atual e um piso mínimo mostra quanta margem ainda existe.",
                        "Use if para validar a condição antes de registrar a margem.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina dois valores, use if e - e deixe margem_setor6 >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use if e -."],
                ["Resultado", "margem_setor6 >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Margem calculada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Crie atual = 35 e piso = 20.",
                "Use if atual >= piso: margem_setor6 = atual - piso.",
                "35 - 20 resulta em 15 (>= 10).",
            ],
        }
    ],
}