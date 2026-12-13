# -*- coding: utf-8 -*-
"""Fase 88 — Cidade 02: Malha Conectada | Conceito: identificar múltiplos com % == 0 dentro de laço."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_mod = any(isinstance(no, ast.BinOp) and isinstance(no.op, ast.Mod) for no in ast.walk(arvore))
    qtd = env.get("multiplos_encontrados")
    if tem_for and tem_mod and isinstance(qtd, int) and not isinstance(qtd, bool) and qtd >= 2:
        return None
    if not (tem_for and tem_mod):
        return "Use um laço for e o operador % para contar múltiplos encontrados."
    return "A variável multiplos_encontrados deve ser inteira e >= 2."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 88,
    "titulo": "Filtro de Múltiplos com %",
    "conceito_logica": "Detecção de múltiplos com resto zero (% == 0) em repetição",
    "boas_vindas_aria": "Na Fase 88 você usa % dentro de um laço para filtrar números que são múltiplos exatos.",
    "missoes": [
        {
            "titulo": "Contar multiplos_encontrados",
            "objetivo": "Use for e % para contar pelo menos 2 múltiplos em multiplos_encontrados.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Múltiplos com %",
                    "paragrafos": [
                        "Quando numero % 3 == 0, significa que numero é múltiplo exato de 3.",
                        "Combinar % com if dentro de um for permite filtrar padrões em sequências.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie multiplos_encontrados = 0, use for e % com if e conte pelo menos 2 múltiplos.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e % no código."],
                ["Contador", "multiplos_encontrados deve ser inteiro >= 2."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Múltiplos filtrados com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Comece com multiplos_encontrados = 0.",
                "Use for n in range(1, 7): e teste if n % 2 == 0:.",
                "Dentro do if, faça multiplos_encontrados += 1.",
            ],
        }
    ],
}