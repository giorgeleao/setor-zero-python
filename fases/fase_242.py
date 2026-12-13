# -*- coding: utf-8 -*-
"""Fase 242 — Cidade 05 | Conceito: ajuste numérico com > em if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    ajuste = env.get("ajuste_pico5")
    if tem_if_else and isinstance(ajuste, (int, float)) and not isinstance(ajuste, bool) and ajuste >= 15:
        return None
    if not tem_if_else:
        return "Use if e else para calcular ajuste_pico5."
    return "A variável ajuste_pico5 deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 242,
    "titulo": "Ajuste por Pico com if / else",
    "conceito_logica": "Decisão if / else com > definindo valor numérico de ajuste",
    "boas_vindas_aria": "Na Fase 242 você usa if e else com > para calcular ajuste_pico5 na Cidade 05.",
    "missoes": [
        {
            "titulo": "Definir ajuste_pico5 >= 15 com if/else",
            "objetivo": "Use if e else para deixar ajuste_pico5 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Ajuste em cenário de pico",
                    "paragrafos": [
                        "Quando uma leitura supera um limite (>), o ramo do if pode aplicar um reforço maior em ajuste_pico5.",
                        "O else trata o cenário abaixo do limite.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável de leitura, use if e else com > e deixe ajuste_pico5 >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Resultado", "ajuste_pico5 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Ajuste por pico calculado! Energia atual: {energia}.",
            "dicas": [
                "Defina leitura = 75.",
                "Use if leitura > 50: ajuste_pico5 = 20 else: ajuste_pico5 = 5.",
                "Com leitura = 75, ajuste_pico5 fica 20 (>= 15).",
            ],
        }
    ],
}