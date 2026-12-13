# -*- coding: utf-8 -*-
"""Fase 148 — Cidade 03 | Conceito: contar múltiplos com % == 0 em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    qtd = env.get("qtd_multiplos")
    if tem_for and tem_mod and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 3:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para contar múltiplos em qtd_multiplos."
    return "A variável qtd_multiplos deve ser inteira e >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 148,
    "titulo": "Contagem de Múltiplos com %",
    "conceito_logica": "Contador de múltiplos exatos (% == 0) dentro de laço for",
    "boas_vindas_aria": "Na Fase 148 você conta quantos números de uma faixa são múltiplos exatos usando %.",
    "missoes": [
        {
            "titulo": "Contar qtd_multiplos >= 3 com for e %",
            "objetivo": "Use for e % para contar pelo menos 3 múltiplos em qtd_multiplos.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contar múltiplos",
                    "paragrafos": [
                        "Quando o resto da divisão por um divisor é zero, o número é múltiplo exato daquele divisor.",
                        "Some +1 no contador sempre que o if for verdadeiro.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie qtd_multiplos = 0, use for e % e conte pelo menos 3 múltiplos.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Contador", "qtd_multiplos inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Múltiplos contados com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Comece com qtd_multiplos = 0.",
                "Use for n in range(1, 10): e if n % 3 == 0: qtd_multiplos += 1.",
                "3, 6 e 9 são múltiplos de 3 (total 3).",
            ],
        }
    ],
}