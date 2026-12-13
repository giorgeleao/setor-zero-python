# -*- coding: utf-8 -*-
"""Fase 255 — Cidade 06 | Conceito: somar números pares com % 2 == 0 em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    soma = env.get("soma_pares6")
    if tem_for and tem_mod and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 12:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para somar números pares em soma_pares6."
    return "Faça soma_pares6 chegar a pelo menos 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 255,
    "titulo": "Soma de Pares na Cidade 06",
    "conceito_logica": "Filtrar e somar números pares (% 2 == 0) em repetição for",
    "boas_vindas_aria": "Na Fase 255 você percorre uma faixa com for e soma os números pares em soma_pares6.",
    "missoes": [
        {
            "titulo": "Acumular soma_pares6 >= 12 com for e %",
            "objetivo": "Use for e % para somar pares e deixar soma_pares6 >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Soma de pares no Setor 6",
                    "paragrafos": [
                        "Testar n % 2 == 0 dentro de um for permite somar apenas os passos pares.",
                        "Acumule o resultado em soma_pares6.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_pares6 = 0, use for e % e termine com soma_pares6 >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Meta", "soma_pares6 >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma de pares na Cidade 06 concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_pares6 = 0.",
                "Use for n in range(1, 9): e if n % 2 == 0: soma_pares6 += n.",
                "2 + 4 + 6 + 8 resulta em 20 (>= 12).",
            ],
        }
    ],
}