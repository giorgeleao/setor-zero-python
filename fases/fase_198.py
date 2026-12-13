# -*- coding: utf-8 -*-
"""Fase 198 — Cidade 06 | Conceito: acumular valores >= limite em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    soma = env.get("soma_limite6")
    if tem_for and tem_if and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 15:
        return None
    if not (tem_for and tem_if):
        return "Use for e if para somar valores >= limite em soma_limite6."
    return "A variável soma_limite6 deve chegar a pelo menos 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 198,
    "titulo": "Acumulador com Corte em for",
    "conceito_logica": "Filtragem por corte mínimo (>=) com acumulador em laço for",
    "boas_vindas_aria": "Na Fase 198 você percorre uma faixa com for e acumula em soma_limite6 apenas valores >= 5.",
    "missoes": [
        {
            "titulo": "Acumular soma_limite6 >= 15 com for e if",
            "objetivo": "Use for e if para somar valores >= 5 e deixar soma_limite6 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Corte mínimo em laço",
                    "paragrafos": [
                        "Usar >= dentro de um if no laço for aceita valores a partir do corte mínimo definido.",
                        "Apenas os valores aceitos são somados em soma_limite6.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_limite6 = 0, use for e if e termine com soma_limite6 >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if."],
                ["Meta", "soma_limite6 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador com corte concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_limite6 = 0.",
                "Use for n in range(1, 8): e if n >= 5: soma_limite6 += n.",
                "5 + 6 + 7 resulta em 18 (>= 15).",
            ],
        }
    ],
}