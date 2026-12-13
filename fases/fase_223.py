# -*- coding: utf-8 -*-
"""Fase 223 — Cidade 05 | Conceito: acumular quadrado de cada passo em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_pow = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Pow) for no in ast.walk(arvore))
    soma = env.get("soma_quadrados5")
    if tem_for and tem_pow and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 14:
        return None
    if not (tem_for and tem_pow):
        return "Use for e potência (**) para somar os quadrados em soma_quadrados5."
    return "Faça soma_quadrados5 chegar a pelo menos 14."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 223,
    "titulo": "Soma de Quadrados em for",
    "conceito_logica": "Elevar cada item ao quadrado (**) e acumular em repetição for",
    "boas_vindas_aria": "Na Fase 223 você eleva cada valor ao quadrado com ** dentro de um for e soma em soma_quadrados5.",
    "missoes": [
        {
            "titulo": "Acumular soma_quadrados5 >= 14 com for e **",
            "objetivo": "Use for e ** para acumular soma_quadrados5 >= 14.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Potência dentro do laço",
                    "paragrafos": [
                        "Combinar ** com um acumulador dentro de for soma potências de cada passo (como 1**2 + 2**2 + 3**2).",
                        "Confira o valor final para garantir que fique >= 14.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_quadrados5 = 0, use for e ** e termine com soma_quadrados5 >= 14.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e **."],
                ["Meta", "soma_quadrados5 >= 14."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de quadrados concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_quadrados5 = 0.",
                "Use for i in range(1, 4): e dentro faça soma_quadrados5 += i ** 2.",
                "1 + 4 + 9 resulta em 14 (>= 14).",
            ],
        }
    ],
}