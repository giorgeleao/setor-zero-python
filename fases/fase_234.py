# -*- coding: utf-8 -*-
"""Fase 234 — Cidade 05 | Conceito: duplicar ou manter valor com if/else."""
import ast


def _inicial(ctx):
    return {"energia": int(ctx.get("energia", 0))}


def _verificar(arvore, saida, env, ini):
    tem_if_else = any(isinstance(no, ast.If) and len(no.orelse) > 0 for no in ast.walk(arvore))
    val = env.get("pulso_ajustado5")
    if tem_if_else and isinstance(val, (int, float)) and not isinstance(val, bool) and val >= 20:
        return None
    if not tem_if_else:
        return "Use if e else para calcular pulso_ajustado5."
    return "A variável pulso_ajustado5 deve ser >= 20."


def _energia_final(env, ini, saida):
    return int(ini["energia"]) + 10


FASE = {
    "numero": 234,
    "titulo": "Ajuste Condicional com if / else",
    "conceito_logica": "Aplicar cálculo condicional em if / else para atualizar variável numérica",
    "boas_vindas_aria": "Na Fase 234 você usa if e else para definir pulso_ajustado5 com valor >= 20.",
    "missoes": [
        {
            "titulo": "Definir pulso_ajustado5 >= 20 com if/else",
            "objetivo": "Use if e else para deixar pulso_ajustado5 >= 20.",
            "secoes": [
                {
                    "titulo": "Novo conceito: Escolher cálculo no if / else",
                    "paragrafos": [
                        "Um bloco if / else pode aplicar um multiplicador ou ajuste diferente conforme a condição.",
                        "Garanta que o ramo executado deixe pulso_ajustado5 >= 20.",
                    ],
                },
                {
                    "titulo": "Meta da missão",
                    "paragrafos": [
                        "Defina uma variável inicial, use if e else e deixe pulso_ajustado5 >= 20.",
                    ],
                    "destaque": True,
                },
            ],
            "regras_ast": [
                ["Estrutura", "Use if e else."],
                ["Resultado", "pulso_ajustado5 >= 20."],
            ],
            "inicial": _inicial,
            "verificar": _verificar,
            "energia_final": _energia_final,
            "sucesso": "Ajuste condicional concluído! Energia atual: {energia}.",
            "dicas": [
                "Crie base = 15.",
                "Use if base >= 10: pulso_ajustado5 = base * 2 else: pulso_ajustado5 = base.",
                "Com base = 15, pulso_ajustado5 fica 30 (>= 20).",
            ],
        }
    ],
}