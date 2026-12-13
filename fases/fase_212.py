# -*- coding: utf-8 -*-
"""Fase 212 — Cidade 05 | Conceito: status textual com <= em if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    estado = env.get("estado_limite7")
    if tem_if_else and isinstance(estado, str) and len(estado.strip()) > 0:
        return None
    if not tem_if_else:
        return "Use if e else para definir estado_limite7."
    return "Defina estado_limite7 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 212,
    "titulo": "Status Textual com <=",
    "conceito_logica": "Decisão if / else com <= definindo rótulo textual",
    "boas_vindas_aria": "Na Fase 212 você usa if e else com <= para definir estado_limite7 como texto.",
    "missoes": [
        {
            "titulo": "Definir estado_limite7 com if e else",
            "objetivo": "Use if e else para atribuir um texto a estado_limite7.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Rótulo com teto máximo",
                    "paragrafos": [
                        "Usar <= em if / else define um rótulo quando o valor está dentro ou abaixo do teto permitido.",
                        "O else cobre os casos acima desse teto.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use if e else com <= e defina estado_limite7 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Variável", "estado_limite7 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Estado com <= definido! Energia atual: {energia}.",
            "dicas": [
                "Crie latencia = 18.",
                'Use if latencia <= 25: estado_limite7 = "rapido" else: estado_limite7 = "lento".',
                "Com latencia = 18, fica 'rapido'.",
            ],
        }
    ],
}