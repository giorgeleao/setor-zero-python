# -*- coding: utf-8 -*-
"""Fase 129 — Cidade 03: Núcleo Violeta | Conceito: if/else dentro de laço for."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_for_if_else = any(
        isinstance(no, ast.For)
        and any(isinstance(sub, ast.If) and len(sub.orelse) > 0 for sub in ast.walk(no))
        for no in ast.walk(arvore)
    )
    pontos = env.get("pontos_ciclo")
    if tem_for_if_else and isinstance(pontos, (int, float)) and not isinstance(pontos, bool) and pontos >= 10:
        return None
    if not tem_for_if_else:
        return "Coloque uma estrutura if / else dentro de um laço for."
    return "A variável pontos_ciclo deve atingir >= 10."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 129,
    "titulo": "Decisão if / else Dentro do for",
    "conceito_logica": "Ramificação if / else a cada passo de um laço for",
    "boas_vindas_aria": "Na Fase 129 você coloca if / else dentro de um laço for para tratar cada passo de um jeito.",
    "missoes": [
        {
            "titulo": "Usar if / else dentro de for para pontos_ciclo >= 10",
            "objetivo": "Use for com if/else interno e deixe pontos_ciclo >= 10.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Decisão por iteração",
                    "paragrafos": [
                        "Ter um if / else dentro do for permite que cada volta do laço escolha entre duas ações.",
                        "Lembre-se de indenter o if dentro do for e o corpo dentro do if/else.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Inicie pontos_ciclo = 0, use for com if/else interno e termine com pontos_ciclo >= 10.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "if / else deve estar dentro de um for."],
                ["Meta", "pontos_ciclo >= 10."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Decisão dentro do laço concluída! Energia atual: {energia}.",
            "dicas": [
                "Comece com pontos_ciclo = 0.",
                "Use for i in range(1, 5): e dentro if i % 2 == 0: pontos_ciclo += 5 else: pontos_ciclo += 2.",
                "2 + 5 + 2 + 5 resulta em 14 (>= 10).",
            ],
        }
    ],
}