# -*- coding: utf-8 -*-
"""Fase 72 — Cidade 02: Malha Conectada | Conceito: acumular valores que crescem a cada passo."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    soma_crescente = env.get("soma_crescente")
    if tem_for and isinstance(soma_crescente, (int, float)) and not isinstance(soma_crescente, bool) and soma_crescente >= 6:
        return None
    if not tem_for:
        return "Use um laço for para somar valores ao longo das repetições."
    return "Faça soma_crescente chegar a pelo menos 6 usando a variável do laço."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 72,
    "titulo": "Soma Progressiva na Malha",
    "conceito_logica": "Acumulador com parcela variável dentro do for",
    "boas_vindas_aria": "Na Fase 72 você soma valores que mudam a cada passo do laço, em vez de somar sempre a mesma quantia.",
    "missoes": [
        {
            "titulo": "Acumular soma_crescente com for",
            "objetivo": "Inicie soma_crescente = 0, use for e some valores até soma_crescente >= 6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Passo variável",
                    "paragrafos": [
                        "Dentro de for passo in range(1, 5):, a variável passo vale 1, depois 2, 3 e 4.",
                        "Somar essa variável ao acumulador faz o total crescer de forma progressiva.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Comece com soma_crescente = 0 e acumule no laço até atingir >= 6.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Repetição", "Use um laço for."],
                ["Meta", "soma_crescente deve ser >= 6."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Soma progressiva registrada! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_crescente = 0.",
                "Use for i in range(1, 5): e dentro faça soma_crescente += i.",
                "A soma de 1 + 2 + 3 + 4 resulta em 10.",
            ],
        }
    ],
}