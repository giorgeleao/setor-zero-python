# -*- coding: utf-8 -*-
"""Fase 224 — Cidade 05 | Conceito: laço while com decremento -= 3 até <= 3."""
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
    nivel = env.get("queda_setor5")
    if tem_while and tem_sub and isinstance(nivel, (int, float)) and not isinstance(nivel, bool) and 0 <= nivel <= 3:
        return None
    if not (tem_while and tem_sub):
        return "Use while com subtração (- ou -=) para reduzir queda_setor5."
    return "Faça queda_setor5 terminar entre 0 e 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 224,
    "titulo": "Queda em Saltos de 3 com while",
    "conceito_logica": "Decremento por salto fixo (-= 3) em repetição while até patamar baixo",
    "boas_vindas_aria": "Na Fase 224 você reduz queda_setor5 de 3 em 3 dentro de um while até chegar a no máximo 3.",
    "missoes": [
        {
            "titulo": "Reduzir queda_setor5 até <= 3 com while",
            "objetivo": "Use while e subtração para deixar queda_setor5 entre 0 e 3.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Decremento escalonado",
                    "paragrafos": [
                        "Subtrair 3 a cada volta faz o valor cair rapidamente até o patamar desejado.",
                        "Confira a condição do while para parar entre 0 e 3.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie queda_setor5 = 15, use while com subtração e termine entre 0 e 3.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use while e subtração."],
                ["Resultado", "queda_setor5 entre 0 e 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Queda em saltos de 3 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com queda_setor5 = 15.",
                "Use while queda_setor5 > 3: e dentro faça queda_setor5 -= 3.",
                "15 -> 12 -> 9 -> 6 -> 3.",
            ],
        }
    ],
}