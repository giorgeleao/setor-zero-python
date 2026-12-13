# -*- coding: utf-8 -*-
"""Fase 155 — Cidade 05 | Conceito: somar números ímpares em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    soma = env.get("soma_impares")
    if tem_for and tem_mod and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 9:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para somar números ímpares em soma_impares."
    return "Faça soma_impares chegar a pelo menos 9."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 155,
    "titulo": "Soma de Ímpares na Malha",
    "conceito_logica": "Filtrar e somar números ímpares (% 2 != 0) em for",
    "boas_vindas_aria": "Na Fase 155 você percorre uma faixa com for e soma os números ímpares em soma_impares.",
    "missoes": [
        {
            "titulo": "Acumular soma_impares >= 9",
            "objetivo": "Use for e % para somar ímpares e deixar soma_impares >= 9.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Soma de ímpares",
                    "paragrafos": [
                        "Números ímpares deixam resto diferente de zero (% 2 != 0) quando divididos por 2.",
                        "Filtrá-los dentro de um for permite somar apenas os passos ímpares.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_impares = 0, use for e % e termine com soma_impares >= 9.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Meta", "soma_impares >= 9."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de ímpares concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_impares = 0.",
                "Use for n in range(1, 8): e if n % 2 != 0: soma_impares += n.",
                "1 + 3 + 5 + 7 resulta em 16 (>= 9).",
            ],
        }
    ],
}