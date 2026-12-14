# -*- coding: utf-8 -*-
"""Fase 275 — Cidade 06 | Conceito: acumular o triplo de cada passo em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    soma = env.get("soma_triplos6")
    if tem_for and tem_mult and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 15:
        return None
    if not (tem_for and tem_mult):
        return "Use for e multiplicação (*) para somar os triplos em soma_triplos6."
    return "Faça soma_triplos6 chegar a pelo menos 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 275,
    "titulo": "Acumulador de Triplos na Cidade 06",
    "conceito_logica": "Multiplicar o passo por 3 antes de acumular em repetição for",
    "boas_vindas_aria": "Na Fase 275 você multiplica cada passo do for por 3 e acumula em soma_triplos6.",
    "missoes": [
        {
            "titulo": "Acumular soma_triplos6 >= 15 com for e *",
            "objetivo": "Use for e * para acumular soma_triplos6 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Triplos no Setor 6",
                    "paragrafos": [
                        "Multiplicar cada índice do laço por 3 antes de somar cria uma progressão triplicada.",
                        "Confira o valor final para garantir que fique >= 15.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_triplos6 = 0, use for e * e termine com soma_triplos6 >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e *."],
                ["Meta", "soma_triplos6 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de triplos na Cidade 06 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_triplos6 = 0.",
                "Use for i in range(1, 5): e dentro faça soma_triplos6 += i * 3.",
                "3 + 6 + 9 + 12 resulta em 30 (>= 15).",
            ],
        }
    ],
}