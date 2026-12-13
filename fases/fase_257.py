# -*- coding: utf-8 -*-
"""Fase 257 — Cidade 06 | Conceito: ajuste numérico com >= dentro de if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    ajuste = env.get("ajuste_limite6")
    if tem_if_else and isinstance(ajuste, (int, float)) and not isinstance(ajuste, bool) and ajuste >= 15:
        return None
    if not tem_if_else:
        return "Use if e else para calcular ajuste_limite6."
    return "A variável ajuste_limite6 deve ser >= 15."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 257,
    "titulo": "Ajuste com >= em if / else",
    "conceito_logica": "Decisão if / else com >= definindo valor numérico",
    "boas_vindas_aria": "Na Fase 257 você usa if e else com >= para calcular ajuste_limite6 na Cidade 06.",
    "missoes": [
        {
            "titulo": "Definir ajuste_limite6 >= 15 com if/else",
            "objetivo": "Use if e else para deixar ajuste_limite6 >= 15.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Limite inclusivo em if / else",
                    "paragrafos": [
                        "Usar >= em if / else aplica o ajuste quando o valor atinge ou supera o limite mínimo.",
                        "O else define o comportamento quando fica abaixo.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Crie uma variável numérica, use if e else com >= e deixe ajuste_limite6 >= 15.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Resultado", "ajuste_limite6 >= 15."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Ajuste com >= calculado! Energia atual: {energia}.",
            "dicas": [
                "Defina nivel = 40.",
                "Use if nivel >= 40: ajuste_limite6 = 20 else: ajuste_limite6 = 5.",
                "Com nivel = 40, ajuste_limite6 fica 20 (>= 15).",
            ],
        }
    ],
}