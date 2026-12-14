# -*- coding: utf-8 -*-
"""Fase 285 — Cidade 06 | Conceito: somar o quadrado de cada passo em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_pow = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Pow) for no in ast.walk(arvore))
    soma = env.get("soma_quadrados6")
    if tem_for and tem_pow and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 14:
        return None
    if not (tem_for and tem_pow):
        return "Use for e potência (**) para somar os quadrados em soma_quadrados6."
    return "Faça soma_quadrados6 chegar a pelo menos 14."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 285,
    "titulo": "Acumulador de Quadrados na Cidade 06",
    "conceito_logica": "Elevar cada passo ao quadrado (**) e acumular em repetição for",
    "boas_vindas_aria": "Na Fase 285 você eleva cada passo do for ao quadrado (**) e acumula em soma_quadrados6.",
    "missoes": [
        {
            "titulo": "Acumular soma_quadrados6 >= 14 com for e **",
            "objetivo": "Use for e ** para acumular soma_quadrados6 >= 14.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Quadrados no Setor 6",
                    "paragrafos": [
                        "Calcular i ** 2 dentro de um laço for acumula a soma dos quadrados de cada passo.",
                        "Confira se soma_quadrados6 atinge pelo menos 14.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_quadrados6 = 0, use for e ** e termine com soma_quadrados6 >= 14.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e **."],
                ["Meta", "soma_quadrados6 >= 14."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de quadrados na Cidade 06 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_quadrados6 = 0.",
                "Use for i in range(1, 4): e dentro faça soma_quadrados6 += i ** 2.",
                "1 + 4 + 9 resulta em 14 (>= 14).",
            ],
        }
    ],
}