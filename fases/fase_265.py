# -*- coding: utf-8 -*-
"""Fase 265 — Cidade 06 | Conceito: somar o dobro de cada passo em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mult = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mult) for no in ast.walk(arvore))
    soma = env.get("soma_dobros6")
    if tem_for and tem_mult and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 12:
        return None
    if not (tem_for and tem_mult):
        return "Use for e multiplicação (*) para somar os dobros em soma_dobros6."
    return "Faça soma_dobros6 chegar a pelo menos 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 265,
    "titulo": "Acumulador de Dobros na Cidade 06",
    "conceito_logica": "Multiplicar cada passo por 2 antes de acumular em repetição for",
    "boas_vindas_aria": "Na Fase 265 você multiplica cada passo do for por 2 e acumula em soma_dobros6.",
    "missoes": [
        {
            "titulo": "Acumular soma_dobros6 >= 12 com for e *",
            "objetivo": "Use for e * para acumular soma_dobros6 >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Dobros em sequência no Setor 6",
                    "paragrafos": [
                        "Multiplicar o item atual por 2 dentro do laço for acumula o dobro de cada passo.",
                        "Confira se soma_dobros6 atinge pelo menos 12.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_dobros6 = 0, use for e * e termine com soma_dobros6 >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e *."],
                ["Meta", "soma_dobros6 >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de dobros na Cidade 06 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_dobros6 = 0.",
                "Use for i in range(1, 5): e dentro faça soma_dobros6 += i * 2.",
                "2 + 4 + 6 + 8 resulta em 20 (>= 12).",
            ],
        }
    ],
}