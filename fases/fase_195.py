# -*- coding: utf-8 -*-
"""Fase 195 — Cidade 06 | Conceito: contar múltiplos de 4 com % 4 == 0 em for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    qtd = env.get("qtd_mult4")
    if tem_for and tem_mod and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 2:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para contar múltiplos de 4 em qtd_mult4."
    return "A variável qtd_mult4 deve ser inteira e >= 2."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 195,
    "titulo": "Contador de Múltiplos de 4",
    "conceito_logica": "Detecção de múltiplos de 4 (% 4 == 0) dentro de laço for",
    "boas_vindas_aria": "Na Fase 195 você usa for e % para contar quantos múltiplos de 4 aparecem na faixa.",
    "missoes": [
        {
            "titulo": "Contar qtd_mult4 >= 2 com for e %",
            "objetivo": "Use for e % para contar pelo menos 2 múltiplos de 4 em qtd_mult4.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Múltiplos de 4",
                    "paragrafos": [
                        "Um número é múltiplo de 4 quando n % 4 == 0.",
                        "Some +1 em qtd_mult4 a cada múltiplo encontrado no laço.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie qtd_mult4 = 0, use for e % e conte pelo menos 2 múltiplos de 4.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Contador", "qtd_mult4 inteiro >= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Múltiplos de 4 contados! Energia atual: {energia}.",
            "dicas": [
                "Comece com qtd_mult4 = 0.",
                "Use for n in range(1, 13): e if n % 4 == 0: qtd_mult4 += 1.",
                "4, 8 e 12 são múltiplos de 4 (total 3).",
            ],
        }
    ],
}