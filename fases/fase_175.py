# -*- coding: utf-8 -*-
"""Fase 175 — Cidade 06 | Conceito: acumular multiplicação do índice em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    soma = env.get("soma_escalada")
    if tem_for and tem_mult and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 15:
        return None
    if not (tem_for and tem_mult):
        return "Use for e multiplicação (*) para acumular em soma_escalada."
    return "Faça soma_escalada chegar a pelo menos 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 175,
    "titulo": "Soma Escalonada em for",
    "conceito_logica": "Acumulador somando produto do passo em repetição for",
    "boas_vindas_aria": "Na Fase 175 você multiplica cada passo do for por um fator e acumula em soma_escalada.",
    "missoes": [
        {
            "titulo": "Acumular soma_escalada >= 15 com for e *",
            "objetivo": "Use for e * para acumular soma_escalada >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Soma escalonada",
                    "paragrafos": [
                        "Multiplicar o índice de cada passo por um número fixo antes de somar cria uma progressão escalonada.",
                        "Confira o total acumulado ao final do laço.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_escalada = 0, use for e * e termine com soma_escalada >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e *."],
                ["Meta", "soma_escalada >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma escalonada concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_escalada = 0.",
                "Use for i in range(1, 5): e dentro faça soma_escalada += i * 2.",
                "2 + 4 + 6 + 8 resulta em 20 (>= 15).",
            ],
        }
    ],
}