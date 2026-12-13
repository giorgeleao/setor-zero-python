# -*- coding: utf-8 -*-
"""Fase 126 — Cidade 03: Núcleo Violeta | Conceito: uso de parênteses para precedência aritmética."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_paren = any(isinstance(no, ast.BinOp) and isinstance(no.left, ast.BinOp) for no in ast.walk(arvore))
    res = env.get("calculo_prioritario")
    if tem_paren and isinstance(res, (int, float)) and not isinstance(res, bool) and res >= 20:
        return None
    if not tem_paren:
        return "Use parênteses para agrupar uma operação aritmética antes de outra em calculo_prioritario."
    return "A variável calculo_prioritario deve ser >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 126,
    "titulo": "Precedência com Parênteses",
    "conceito_logica": "Controle da ordem de avaliação aritmética com parênteses",
    "boas_vindas_aria": "Na Fase 126 você usa parênteses para deixar explícito qual conta acontece primeiro.",
    "missoes": [
        {
            "titulo": "Calcular calculo_prioritario >= 20 com parênteses",
            "objetivo": "Use parênteses em uma expressão numérica para obter calculo_prioritario >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Ordem de precedência",
                    "paragrafos": [
                        "Parênteses deixam clara a intenção do cálculo e evitam erros de prioridade entre soma, multiplicação e divisão.",
                        "O que está dentro dos parênteses é resolvido primeiro.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Calcule calculo_prioritario usando parênteses e deixe o resultado >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Expressão", "Use operação composta com parênteses."],
                ["Resultado", "calculo_prioritario >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Precedência aritmética aplicada! Energia atual: {energia}.",
            "dicas": [
                "Experimente calculo_prioritario = (4 + 6) * 3.",
                "(4 + 6) vale 10, e 10 * 3 resulta em 30 (>= 20).",
                "Confira o nome da variável: calculo_prioritario.",
            ],
        }
    ],
}