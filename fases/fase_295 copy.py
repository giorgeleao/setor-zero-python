# -*- coding: utf-8 -*-
"""Fase 295 — Cidade 06 | Conceito: somar múltiplos de 5 com % 5 == 0 em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    soma = env.get("soma_mult5_6")
    if tem_for and tem_mod and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 15:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para somar múltiplos de 5 em soma_mult5_6."
    return "Faça soma_mult5_6 chegar a pelo menos 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 295,
    "titulo": "Soma de Múltiplos de 5 no Setor 6",
    "conceito_logica": "Filtrar e somar múltiplos de 5 (% 5 == 0) em repetição for",
    "boas_vindas_aria": "Na Fase 295 você percorre uma faixa com for e soma os múltiplos de 5 em soma_mult5_6.",
    "missoes": [
        {
            "titulo": "Acumular soma_mult5_6 >= 15 com for e %",
            "objetivo": "Use for e % para somar múltiplos de 5 e deixar soma_mult5_6 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Soma de múltiplos de 5",
                    "paragrafos": [
                        "Testar n % 5 == 0 dentro de um for permite selecionar apenas múltiplos de 5.",
                        "Acumule esses valores em soma_mult5_6.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_mult5_6 = 0, use for e % e termine com soma_mult5_6 >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Meta", "soma_mult5_6 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de múltiplos de 5 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_mult5_6 = 0.",
                "Use for n in range(1, 16): e if n % 5 == 0: soma_mult5_6 += n.",
                "5 + 10 + 15 resulta em 30 (>= 15).",
            ],
        }
    ],
}