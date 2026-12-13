# -*- coding: utf-8 -*-
"""Fase 173 — Cidade 04 | Conceito: definir estado textual com > em if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    estado = env.get("estado_setor6")
    if tem_if_else and isinstance(estado, str) and len(estado.strip()) > 0:
        return None
    if not tem_if_else:
        return "Use if e else para definir estado_setor6."
    return "Defina estado_setor6 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 173,
    "titulo": "Estado Textual com if / else",
    "conceito_logica": "Atribuição de rótulo textual por comparação em if / else",
    "boas_vindas_aria": "Na Fase 173 você usa if e else com > para definir estado_setor6 como texto.",
    "missoes": [
        {
            "titulo": "Definir estado_setor6 com if e else",
            "objetivo": "Use if e else para atribuir um texto a estado_setor6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Rótulos em if / else",
                    "paragrafos": [
                        "Comparações com > podem escolher entre textos descritivos (como 'estavel' ou 'alerta').",
                        "Certifique-se de colocar aspas no texto.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use if e else com > e defina estado_setor6 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Variável", "estado_setor6 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Estado textual definido! Energia atual: {energia}.",
            "dicas": [
                "Crie sinal = 60.",
                'Use if sinal > 40: estado_setor6 = "estavel" else: estado_setor6 = "baixo".',
                "Com sinal = 60, o texto fica 'estavel'.",
            ],
        }
    ],
}