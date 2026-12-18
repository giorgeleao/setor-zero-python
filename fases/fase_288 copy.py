# -*- coding: utf-8 -*-
"""Fase 288 — Cidade 06 | Conceito: contar valores pares a partir de 4 em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    qtd = env.get("qtd_pares4_6")
    if tem_for and tem_mod and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 2:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para contar números pares em qtd_pares4_6."
    return "A variável qtd_pares4_6 deve ser inteira e >= 2."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 288,
    "titulo": "Pares a Partir de 4 no Setor 6",
    "conceito_logica": "Contador de números pares (% 2 == 0) em faixa inicializada em 4",
    "boas_vindas_aria": "Na Fase 288 você percorre uma faixa a partir de 4 com for e conta números pares em qtd_pares4_6.",
    "missoes": [
        {
            "titulo": "Contar qtd_pares4_6 >= 2 com for e %",
            "objetivo": "Use for e % para contar pelo menos 2 números pares em qtd_pares4_6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Pares a partir de 4",
                    "paragrafos": [
                        "Começar o range() em 4 avalia apenas valores a partir desse ponto da malha.",
                        "Some +1 em qtd_pares4_6 cada vez que n % 2 == 0 for verdadeiro.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie qtd_pares4_6 = 0, use for e % e conte pelo menos 2 números pares.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Contador", "qtd_pares4_6 inteiro >= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Pares a partir de 4 contados! Energia atual: {energia}.",
            "dicas": [
                "Comece com qtd_pares4_6 = 0.",
                "Use for n in range(4, 11): e if n % 2 == 0: qtd_pares4_6 += 1.",
                "4, 6, 8 e 10 são pares (total 4).",
            ],
        }
    ],
}