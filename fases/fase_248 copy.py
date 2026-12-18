# -*- coding: utf-8 -*-
"""Fase 248 — Cidade 05 | Conceito: acumular valores estritamente > 4 em laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    tem_if = any(isinstance(no, ast.If) for no in ast.walk(arvore))
    soma = env.get("soma_maior4_5")
    if tem_for and tem_if and isinstance(soma, (int, float)) and not isinstance(soma, bool) and soma >= 15:
        return None
    if not (tem_for and tem_if):
        return "Use for e if para somar valores > 4 em soma_maior4_5."
    return "A variável soma_maior4_5 deve chegar a pelo menos 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 248,
    "titulo": "Acumulador Acima de 4 em for",
    "conceito_logica": "Filtragem estrita (> 4) com acumulador em repetição for",
    "boas_vindas_aria": "Na Fase 248 você percorre uma faixa com for e acumula em soma_maior4_5 apenas valores > 4.",
    "missoes": [
        {
            "titulo": "Acumular soma_maior4_5 >= 15 com for e if",
            "objetivo": "Use for e if para somar valores > 4 e deixar soma_maior4_5 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Filtro estrito em acumulador",
                    "paragrafos": [
                        "Usar > 4 dentro de um if no laço for soma apenas os valores estritamente acima de 4.",
                        "Valores iguais a 4 ou menores ficam de fora da soma.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie soma_maior4_5 = 0, use for e if e termine com soma_maior4_5 >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estruturas", "Use for e if."],
                ["Meta", "soma_maior4_5 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Acumulador acima de 4 concluído! Energia atual: {energia}.",
            "dicas": [
                "Comece com soma_maior4_5 = 0.",
                "Use for n in range(1, 9): e if n > 4: soma_maior4_5 += n.",
                "5 + 6 + 7 + 8 resulta em 26 (>= 15).",
            ],
        }
    ],
}