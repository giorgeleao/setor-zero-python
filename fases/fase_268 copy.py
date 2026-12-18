# -*- coding: utf-8 -*-
"""Fase 268 — Cidade 06 | Conceito: contar múltiplos de 3 com % 3 == 0 em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    qtd = env.get("qtd_mult3_6")
    if tem_for and tem_mod and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 2:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para contar múltiplos de 3 em qtd_mult3_6."
    return "A variável qtd_mult3_6 deve ser inteira e >= 2."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 268,
    "titulo": "Contador de Múltiplos de 3 no Setor 6",
    "conceito_logica": "Detecção de múltiplos de 3 (% 3 == 0) dentro de laço for",
    "boas_vindas_aria": "Na Fase 268 você usa for e % para contar quantos múltiplos de 3 aparecem na faixa.",
    "missoes": [
        {
            "titulo": "Contar qtd_mult3_6 >= 2 com for e %",
            "objetivo": "Use for e % para contar pelo menos 2 múltiplos de 3 em qtd_mult3_6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Múltiplos de 3 no Setor 6",
                    "paragrafos": [
                        "Um número é múltiplo de 3 quando o resto da divisão por 3 é zero (n % 3 == 0).",
                        "Some +1 em qtd_mult3_6 a cada múltiplo encontrado.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie qtd_mult3_6 = 0, use for e % e conte pelo menos 2 múltiplos de 3.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Contador", "qtd_mult3_6 inteiro >= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Múltiplos de 3 na Cidade 06 contados! Energia atual: {energia}.",
            "dicas": [
                "Comece com qtd_mult3_6 = 0.",
                "Use for n in range(1, 10): e if n % 3 == 0: qtd_mult3_6 += 1.",
                "3, 6 e 9 são múltiplos de 3 (total 3).",
            ],
        }
    ],
}