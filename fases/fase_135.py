# -*- coding: utf-8 -*-
"""Fase 135 — Cidade 03 | Conceito: contagem de passos em laço for com += 1."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    cont = env.get("contagem_setor4")
    if tem_for and isinstance(cont, int) and not isinstance(cont, bool) and cont >= 4:
        return None
    if not tem_for:
        return "Use um laço for para incrementar contagem_setor4."
    return "A variável contagem_setor4 deve ser inteira e >= 4."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 135,
    "titulo": "Contador de Etapas em Laço for",
    "conceito_logica": "Contagem direta de iterações com += 1 dentro de for",
    "boas_vindas_aria": "Na Fase 135 você usa um laço for para contar etapas em contagem_setor4.",
    "missoes": [
        {
            "titulo": "Contar contagem_setor4 >= 4 com for",
            "objetivo": "Inicie contagem_setor4 = 0, use for e some +1 até >= 4.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Contar repetições",
                    "paragrafos": [
                        "Mesmo quando o range() tem um tamanho específico, manter uma variável contadora ajuda a acompanhar o avanço.",
                        "Some +1 em contagem_setor4 a cada volta do laço.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie contagem_setor4 = 0, use for e incremente até contagem_setor4 >= 4.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Laço", "Use for."],
                ["Contador", "contagem_setor4 inteiro >= 4."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Etapas contadas na Cidade 03! Energia atual: {energia}.",
            "dicas": [
                "Comece com contagem_setor4 = 0.",
                "Use for i in range(4): e dentro faça contagem_setor4 += 1.",
                "Ao final, contagem_setor4 vale 4 (>= 4).",
            ],
        }
    ],
}