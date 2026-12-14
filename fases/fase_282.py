# -*- coding: utf-8 -*-
"""Fase 282 — Cidade 06 | Conceito: rótulo textual com > em if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    rotulo = env.get("estado_sinal6")
    if tem_if_else and isinstance(rotulo, str) and len(rotulo.strip()) > 0:
        return None
    if not tem_if_else:
        return "Use if e else para definir estado_sinal6."
    return "Defina estado_sinal6 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 282,
    "titulo": "Rótulo com > em if / else",
    "conceito_logica": "Decisão if / else com > definindo rótulo textual",
    "boas_vindas_aria": "Na Fase 282 você usa if e else com > para definir estado_sinal6 como texto.",
    "missoes": [
        {
            "titulo": "Definir estado_sinal6 com if e else",
            "objetivo": "Use if e else para atribuir um texto a estado_sinal6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Comparação > em if / else",
                    "paragrafos": [
                        "Usar > dentro de um if / else permite escolher um texto quando o valor supera um limite.",
                        "O else define o rótulo alternativo quando não supera.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use if e else com > e defina estado_sinal6 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Variável", "estado_sinal6 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Estado do sinal definido! Energia atual: {energia}.",
            "dicas": [
                "Crie potencia = 80.",
                'Use if potencia > 50: estado_sinal6 = "forte" else: estado_sinal6 = "fraco".',
                "Com potencia = 80, estado_sinal6 fica 'forte'.",
            ],
        }
    ],
}