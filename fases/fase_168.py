# -*- coding: utf-8 -*-
"""Fase 168 — Cidade 04 | Conceito: contar números pares em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    qtd = env.get("qtd_pares")
    if tem_for and tem_mod and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 3:
        return None
    if not (tem_for and tem_mod):
        return "Use for e % para contar números pares em qtd_pares."
    return "A variável qtd_pares deve ser inteira e >= 3."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 168,
    "titulo": "Contador de Pares em for",
    "conceito_logica": "Contagem de números pares (% 2 == 0) em repetição for",
    "boas_vindas_aria": "Na Fase 168 você percorre uma faixa com for e conta quantos números pares aparecem.",
    "missoes": [
        {
            "titulo": "Contar qtd_pares >= 3 com for e %",
            "objetivo": "Use for e % para contar pelo menos 3 pares em qtd_pares.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contar pares",
                    "paragrafos": [
                        "Testar n % 2 == 0 dentro de um for permite identificar cada número par da sequência.",
                        "Some +1 em qtd_pares cada vez que a condição for verdadeira.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie qtd_pares = 0, use for e % e conte pelo menos 3 números pares.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e %."],
                ["Contador", "qtd_pares inteiro >= 3."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Números pares contados com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Comece com qtd_pares = 0.",
                "Use for n in range(1, 8): e if n % 2 == 0: qtd_pares += 1.",
                "2, 4 e 6 são pares (total 3).",
            ],
        }
    ],
}