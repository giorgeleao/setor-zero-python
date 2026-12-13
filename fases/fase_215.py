# -*- coding: utf-8 -*-
"""Fase 215 — Cidade 05 | Conceito: acumular o triplo de cada passo em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    soma = env.get("soma_triplos7")
    if tem_for and tem_mult and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 15:
        return None
    if not (tem_for and tem_mult):
        return "Use for e multiplicação (*) para somar o triplo de cada passo em soma_triplos7."
    return "Faça soma_triplos7 chegar a pelo menos 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 215,
    "titulo": "Acumulador de Triplos em for",
    "conceito_logica": "Multiplicar o passo por 3 antes de acumular em repetição for",
    "boas_vindas_aria": "Na Fase 215 você multiplica cada passo do for por 3 e acumula em soma_triplos7.",
    "missoes": [
        {
            "titulo": "Acumular soma_triplos7 >= 15 com for e *",
            "objetivo": "Use for e * para acumular soma_triplos7 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Soma de triplos",
                    "paragrafos": [
                        "Dentro de um for, multiplicar o índice atual por 3 antes de somar cria um acumulador triplicado.",
                        "Confira o total ao final das iterações.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_triplos7 = 0, use for e * e termine com soma_triplos7 >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e *."],
                ["Meta", "soma_triplos7 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de triplos concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_triplos7 = 0.",
                "Use for i in range(1, 5): e dentro faça soma_triplos7 += i * 3.",
                "3 + 6 + 9 + 12 resulta em 30 (>= 15).",
            ],
        }
    ],
}