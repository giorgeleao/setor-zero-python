# -*- coding: utf-8 -*-
"""Fase 189 — Cidade 06 | Conceito: if / elif / else dentro de laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for_elif = any(
        isinstance(no, ast.For)
        and any(
            isinstance(sub, ast.If)
            and len(sub.orelse) == 1
            and isinstance(sub.orelse[0], ast.If)
            for sub in ast.walk(no)
        )
        for no in ast.walk(arvore)
    )
    pontos = env.get("pontos_faixa6")
    if tem_for_elif and isinstance(pontos, (int, float)) and not isinstance(pontos, bool) and pontos >= 12:
        return None
    if not tem_for_elif:
        return "Coloque um bloco if / elif / else dentro de um laço for."
    return "A variável pontos_faixa6 deve atingir >= 12."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 189,
    "titulo": "Faixas com if / elif Dentro do for",
    "conceito_logica": "Decisão em múltiplas faixas (if / elif / else) dentro de laço for",
    "boas_vindas_aria": "Na Fase 189 você usa if, elif e else dentro de um for para pontuar cada passo conforme a faixa.",
    "missoes": [
        {
            "titulo": "Usar if / elif / else dentro de for para pontos_faixa6 >= 12",
            "objetivo": "Use for com if/elif/else interno e deixe pontos_faixa6 >= 12.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Múltiplas faixas por passo",
                    "paragrafos": [
                        "Ter if / elif / else dentro de um for permite classificar cada etapa em três níveis diferentes.",
                        "Confira a indentação para que todo o bloco pertença ao for.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie pontos_faixa6 = 0, use for com if/elif/else interno e termine com pontos_faixa6 >= 12.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "if / elif / else deve estar dentro de um for."],
                ["Meta", "pontos_faixa6 >= 12."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Faixas dentro do laço concluídas! Energia atual: {energia}.",
            "dicas": [
                "Comece com pontos_faixa6 = 0.",
                "Use for i in range(1, 6): e dentro if i < 2: pontos_faixa6 += 1 elif i < 4: pontos_faixa6 += 3 else: pontos_faixa6 += 5.",
                "1 + 3 + 3 + 5 + 5 resulta em 17 (>= 12).",
            ],
        }
    ],
}