# -*- coding: utf-8 -*-
"""Fase 193 — Cidade 06 | Conceito: laço while reduzindo até zero."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_while = any(isinstance(no, ast.While) for no in ast.walk(arvore))
    tem_sub = any(
        (isinstance(no, ast.AugAssign) and isinstance(no.op, ast.Sub))
        or (isinstance(no, ast.BinOp) and isinstance(no.op, ast.Sub))
        for no in ast.walk(arvore)
    )
    saldo = env.get("saldo_zero")
    if tem_while and tem_sub and isinstance(saldo, (int, float)) and not isinstance(saldo, bool) and saldo == 0:
        return None
    if not (tem_while and tem_sub):
        return "Use while com subtração (- ou -=) para reduzir saldo_zero até 0."
    return "Faça saldo_zero chegar exatamente a 0 ao final do while."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 193,
    "titulo": "Contagem Até Zero com while",
    "conceito_logica": "Laço while decrescente até atingir valor zero",
    "boas_vindas_aria": "Na Fase 193 você reduz saldo_zero dentro de um while até chegar a 0.",
    "missoes": [
        {
            "titulo": "Zerar saldo_zero com laço while",
            "objetivo": "Use while e subtração para deixar saldo_zero igual a 0.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Parada em zero",
                    "paragrafos": [
                        "Um laço while pode descontar um valor fixo a cada passo até chegar a 0.",
                        "Escolha um passo que divida o valor inicial de forma exata para terminar em 0.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie saldo_zero > 0, use while com subtração e termine com saldo_zero == 0.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use while e subtração."],
                ["Resultado", "saldo_zero deve ser igual a 0."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Saldo zerado com while! Energia atual: {energia}.",
            "dicas": [
                "Comece com saldo_zero = 12.",
                "Use while saldo_zero > 0: e dentro faça saldo_zero -= 3.",
                "12 -> 9 -> 6 -> 3 -> 0.",
            ],
        }
    ],
}