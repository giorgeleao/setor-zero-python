# -*- coding: utf-8 -*-
"""Fase 209 — Cidade 05 | Conceito: contar múltiplos de 5 com % 5 == 0 em for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    qtd = env.get("qtd_mult5")
    if tem_for and tem_mod and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 2:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para contar múltiplos de 5 em qtd_mult5."
    return "A variável qtd_mult5 deve ser inteira e >= 2."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 209,
    "titulo": "Contador de Múltiplos de 5",
    "conceito_logica": "Detecção de múltiplos de 5 (% 5 == 0) dentro de laço for",
    "boas_vindas_aria": "Na Fase 209 você usa for e % para contar quantos múltiplos de 5 aparecem na faixa.",
    "missoes": [
        {
            "titulo": "Contar qtd_mult5 >= 2 com for e %",
            "objetivo": "Use for e % para contar pelo menos 2 múltiplos de 5 em qtd_mult5.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Múltiplos de 5",
                    "paragrafos": [
                        "Um número é múltiplo de 5 quando o resto da divisão por 5 é zero (n % 5 == 0).",
                        "Some +1 em qtd_mult5 a cada múltiplo encontrado no laço.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie qtd_mult5 = 0, use for e % e conte pelo menos 2 múltiplos de 5.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Contador", "qtd_mult5 inteiro >= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Múltiplos de 5 contados! Energia atual: {energia}.",
            "dicas": [
                "Comece com qtd_mult5 = 0.",
                "Use for n in range(1, 16): e if n % 5 == 0: qtd_mult5 += 1.",
                "5, 10 e 15 são múltiplos de 5 (total 3).",
            ],
        }
    ],
}