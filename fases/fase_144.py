# -*- coding: utf-8 -*-
"""Fase 144 — Cidade 04 | Conceito: somar números pares em faixa com range()."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    soma = env.get("soma_pares")
    if tem_for and tem_mod and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 12:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para somar apenas números pares em soma_pares."
    return "Faça soma_pares chegar a pelo menos 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 144,
    "titulo": "Soma de Pares na Malha",
    "conceito_logica": "Filtrar e somar números pares com % 2 == 0 em for",
    "boas_vindas_aria": "Na Fase 144 você percorre uma faixa com for e soma apenas os números pares em soma_pares.",
    "missoes": [
        {
            "titulo": "Acumular soma_pares >= 12",
            "objetivo": "Use for e % para somar pares e deixar soma_pares >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Soma de pares",
                    "paragrafos": [
                        "Combinar for com if n % 2 == 0: filtra apenas os valores pares da sequência.",
                        "Em seguida, somamos esses valores em soma_pares.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_pares = 0, use for e % e termine com soma_pares >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Meta", "soma_pares >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de pares concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_pares = 0.",
                "Use for n in range(2, 9): e if n % 2 == 0: soma_pares += n.",
                "2 + 4 + 6 + 8 resulta em 20 (>= 12).",
            ],
        }
    ],
}