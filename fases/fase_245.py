# -*- coding: utf-8 -*-
"""Fase 245 — Cidade 05 | Conceito: contar múltiplos de 3 a partir de 6 em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    qtd = env.get("qtd_mult3_5")
    if tem_for and tem_mod and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 2:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para contar múltiplos de 3 em qtd_mult3_5."
    return "A variável qtd_mult3_5 deve ser inteira e >= 2."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 245,
    "titulo": "Múltiplos de 3 a Partir de 6",
    "conceito_logica": "Contador de múltiplos de 3 (% 3 == 0) em faixa inicializada em 6",
    "boas_vindas_aria": "Na Fase 245 você percorre uma faixa a partir de 6 com for e conta múltiplos de 3 em qtd_mult3_5.",
    "missoes": [
        {
            "titulo": "Contar qtd_mult3_5 >= 2 com for e %",
            "objetivo": "Use for e % para contar pelo menos 2 múltiplos de 3 em qtd_mult3_5.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Faixa deslocada com %",
                    "paragrafos": [
                        "Começar o range() em 6 foca a contagem em valores mais altos da malha.",
                        "Some +1 em qtd_mult3_5 cada vez que n % 3 == 0 for verdadeiro.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie qtd_mult3_5 = 0, use for e % e conte pelo menos 2 múltiplos de 3.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Contador", "qtd_mult3_5 inteiro >= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Múltiplos de 3 contados! Energia atual: {energia}.",
            "dicas": [
                "Comece com qtd_mult3_5 = 0.",
                "Use for n in range(6, 13): e if n % 3 == 0: qtd_mult3_5 += 1.",
                "6, 9 e 12 são múltiplos de 3 (total 3).",
            ],
        }
    ],
}