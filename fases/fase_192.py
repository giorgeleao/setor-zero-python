# -*- coding: utf-8 -*-
"""Fase 192 — Cidade 04 | Conceito: status textual com >= em if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    status = env.get("status_setor6")
    if tem_if_else and isinstance(status, str) and len(status.strip()) > 0:
        return None
    if not tem_if_else:
        return "Use if e else para definir status_setor6."
    return "Defina status_setor6 como um texto não vazio."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 192,
    "titulo": "Status Textual com >=",
    "conceito_logica": "Decisão if / else com >= definindo rótulo textual",
    "boas_vindas_aria": "Na Fase 192 você usa if e else com >= para definir status_setor6 como texto.",
    "missoes": [
        {
            "titulo": "Definir status_setor6 com if e else",
            "objetivo": "Use if e else para atribuir um texto a status_setor6.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Rótulo com limite mínimo",
                    "paragrafos": [
                        "Usar >= em if / else define um rótulo quando o valor atinge ou supera o patamar mínimo.",
                        "O else cobre os valores abaixo desse patamar.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use if e else com >= e defina status_setor6 (texto).",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Variável", "status_setor6 deve ser texto não vazio."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Status textual definido! Energia atual: {energia}.",
            "dicas": [
                "Crie carga = 50.",
                'Use if carga >= 50: status_setor6 = "pronto" else: status_setor6 = "aguardando".',
                "Com carga = 50, fica 'pronto'.",
            ],
        }
    ],
}